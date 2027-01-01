#!/bin/bash
# Lab: a site-to-site VPN with WireGuard — reach the office file server from home, through the internet, encrypted.
# office LAN 10.1.0.0/24 (router .1, file server .10) — office router WAN 203.0.113.10
# home   LAN 10.2.0.0/24 (router .1, laptop .50)       — home router WAN 198.51.100.20
# "internet" router in the middle: 203.0.113.1 and 198.51.100.1, knows only public networks (like the real internet).
# Tunnel: wg-office / wg-home on the two routers, 10.99.0.1 (office) <-> 10.99.0.2 (home), UDP 51820.
# WireGuard runs as wireguard-go (the official userspace implementation; this cloud kernel has no wireguard module).
# Real commands; every output in the video comes from this script. Usage: wireguard_vpn.sh <outdir>
set -u
OUT=${1:-out}; rm -rf $OUT; mkdir -p $OUT
NS="office home internet server laptop"
pkill -f "wireguard-go wg-" 2>/dev/null; pkill -f wglab 2>/dev/null
for n in $NS; do ip netns del $n 2>/dev/null; done
for n in $NS; do ip netns add $n; ip -n $n link set lo up; mkdir -p /etc/netns/$n; echo "nameserver 10.1.0.1" > /etc/netns/$n/resolv.conf; done
x(){ ip netns exec "$@"; }
run(){ f=$1; n=$2; shift 2; echo "$n|$*" > $OUT/$f.cmd; x $n bash -c "$*" > $OUT/$f.txt 2>&1; echo "== $f ($n): $*"; cat $OUT/$f.txt; }
link(){ ip link add $2 netns $1 type veth peer name $4 netns $3; ip -n $1 link set $2 up; ip -n $3 link set $4 up; }
# ---- LANs
link office lan0 server eth0; x office ip addr add 10.1.0.1/24 dev lan0; x server ip addr add 10.1.0.10/24 dev eth0; x server ip route add default via 10.1.0.1
link home lan0 laptop eth0;   x home ip addr add 10.2.0.1/24 dev lan0;   x laptop ip addr add 10.2.0.50/24 dev eth0; x laptop ip route add default via 10.2.0.1
# ---- WANs through the internet router
link office wan0 internet to-office; x office ip addr add 203.0.113.10/24 dev wan0; x internet ip addr add 203.0.113.1/24 dev to-office
link home wan0 internet to-home;     x home ip addr add 198.51.100.20/24 dev wan0;  x internet ip addr add 198.51.100.1/24 dev to-home
x office ip route add default via 203.0.113.1; x home ip route add default via 198.51.100.1
for n in office home internet; do x $n sysctl -qw net.ipv4.ip_forward=1; done
# ---- normal home/office routers: NAT to the internet
for n in office home; do x $n iptables -t nat -A POSTROUTING -o wan0 -j MASQUERADE; done
# ---- the file server
x server bash -c 'mkdir -p /tmp/wglab && cd /tmp/wglab && printf "office file server\nbudget-2027.xlsx\ncontracts/\n" > index.html && exec -a wglab-web python3 -m http.server 80 > /tmp/wglab-web.log 2>&1 &'
sleep 1.5

# ======== STEP 1: the problem — private office addresses are not reachable over the internet
run 01-ping-before laptop "ping -c 2 -W 1 10.1.0.10"
run 02-route-internet internet "ip route"
run 02b-curl-public laptop "curl -sS -m 3 http://203.0.113.10/"

# ======== STEP 2: keys
umask 077; mkdir -p /tmp/wglab-keys; K=/tmp/wglab-keys
for n in office home; do wg genkey > $K/$n.key; wg pubkey < $K/$n.key > $K/$n.pub; done
echo "office|wg genkey | tee office.key | wg pubkey" > $OUT/03-keys-office.cmd; cat $K/office.pub > $OUT/03-keys-office.txt
echo "home|wg genkey | tee home.key | wg pubkey" > $OUT/03-keys-home.cmd; cat $K/home.pub > $OUT/03-keys-home.txt
cat $OUT/03-keys-*.txt
OPUB=$(cat $K/office.pub); HPUB=$(cat $K/home.pub)

# ======== STEP 3: the tunnel interface on both routers (only the tunnel addresses allowed)
for n in office home; do x $n env WG_I_PREFER_BUGGY_USERSPACE_TO_POLISHED_KMOD=1 wireguard-go wg-$n >/dev/null 2>&1; done
sleep 1
x office wg set wg-office listen-port 51820 private-key $K/office.key peer $HPUB endpoint 198.51.100.20:51820 allowed-ips 10.99.0.2/32
x office ip addr add 10.99.0.1/24 dev wg-office; x office ip link set wg-office up
x home wg set wg-home listen-port 51820 private-key $K/home.key peer $OPUB endpoint 203.0.113.10:51820 allowed-ips 10.99.0.1/32
x home ip addr add 10.99.0.2/24 dev wg-home; x home ip link set wg-home up
x office wg showconf wg-office | sed 's/^PrivateKey = .*/PrivateKey = (hidden)/' > $OUT/04-conf-office.txt
echo "office|wg showconf wg-office | sed 's/^PrivateKey = .*/PrivateKey = (hidden)/'" > $OUT/04-conf-office.cmd
run 05-wg-before home "wg show wg-home"
# watch the wire on the internet router while the first packet goes through the tunnel
x internet timeout 5 tcpdump -n -i to-home -c 4 udp port 51820 > $OUT/07-tcpdump-internet.txt 2>/dev/null & TD=$!; sleep 0.7
echo "internet|tcpdump -n -i to-home -c 4 udp port 51820" > $OUT/07-tcpdump-internet.cmd
run 06-ping-tunnel home "ping -c 3 -W 1 10.99.0.1"
wait $TD; cat $OUT/07-tcpdump-internet.txt
run 08-wg-after home "wg show wg-home"

# ======== STEP 4: first failure — the LAN behind the tunnel is still unreachable (no route into the tunnel)
run 09-ping-lan-fail laptop "ping -c 2 -W 1 10.1.0.10"
run 10-route-get home "ip route get 10.1.0.10"
# fix on the home side only: allow the office LAN on this peer and route it into the tunnel
x home wg set wg-home peer $OPUB allowed-ips 10.99.0.1/32,10.1.0.0/24
x home ip route add 10.1.0.0/24 dev wg-home
echo "home|wg set wg-home peer $OPUB allowed-ips 10.99.0.1/32,10.1.0.0/24; ip route add 10.1.0.0/24 dev wg-home" > $OUT/11-fix-home.cmd
: > $OUT/11-fix-home.txt   # wg set / ip route add print nothing
run 11b-route-get home "ip route get 10.1.0.10"

# ======== STEP 5: second failure — cryptokey routing drops it on the office side
x home timeout 5 tcpdump -n -i wg-home -c 2 icmp > $OUT/12-tcpdump-home-wg.txt 2>&1 & T1=$!
x office timeout 5 tcpdump -n -i wg-office -c 2 icmp > $OUT/12-tcpdump-office-wg.txt 2>&1 & T2=$!
x server timeout 5 tcpdump -n -i eth0 -c 2 icmp > $OUT/12-tcpdump-server.txt 2>&1 & T3=$!
sleep 0.7
run 12-ping-lan-fail2 laptop "ping -c 2 -W 1 10.1.0.10"
wait $T1 $T2 $T3
echo "home|tcpdump -n -i wg-home -c 2 icmp" > $OUT/12-tcpdump-home-wg.cmd
echo "office|tcpdump -n -i wg-office -c 2 icmp" > $OUT/12-tcpdump-office-wg.cmd
echo "server|tcpdump -n -i eth0 -c 2 icmp" > $OUT/12-tcpdump-server.cmd
echo "--- home wg-home:"; cat $OUT/12-tcpdump-home-wg.txt; echo "--- office wg-office:"; cat $OUT/12-tcpdump-office-wg.txt; echo "--- server:"; cat $OUT/12-tcpdump-server.txt
run 13-wg-office office "wg show wg-office allowed-ips"
# fix on the office side
x office wg set wg-office peer $HPUB allowed-ips 10.99.0.2/32,10.2.0.0/24
x office ip route add 10.2.0.0/24 dev wg-office
echo "office|wg set wg-office peer $HPUB allowed-ips 10.99.0.2/32,10.2.0.0/24; ip route add 10.2.0.0/24 dev wg-office" > $OUT/14-fix-office.cmd; : > $OUT/14-fix-office.txt
run 14b-wg-office office "wg show wg-office allowed-ips"

# ======== STEP 6: it works — and what the internet sees
run 15-ping-lan-ok laptop "ping -c 3 -W 1 10.1.0.10"
run 16-curl-ok laptop "curl -sS -m 3 http://10.1.0.10/"
echo "internet|tcpdump -n -i to-home -A udp port 51820 > cap.txt" > $OUT/17a-capture.cmd; : > $OUT/17a-capture.txt
x internet timeout 6 tcpdump -n -i to-home -A udp port 51820 > /tmp/wglab-cap.txt 2>/dev/null & TD=$!; sleep 0.7
x laptop curl -sS -m 3 http://10.1.0.10/ >/dev/null 2>&1; sleep 1; x laptop curl -sS -m 3 http://10.1.0.10/ >/dev/null 2>&1
wait $TD
echo "internet|grep -c budget cap.txt" > $OUT/17-grep-wire.cmd
grep -c budget /tmp/wglab-cap.txt > $OUT/17-grep-wire.txt
echo "internet|grep -c UDP cap.txt" > $OUT/17b-count-wire.cmd
grep -c "UDP" /tmp/wglab-cap.txt > $OUT/17b-count-wire.txt
x server grep -h GET /tmp/wglab-web.log > $OUT/18-server-log.txt; echo "server|grep GET /tmp/wglab-web.log" > $OUT/18-server-log.cmd
cat $OUT/17-grep-wire.txt $OUT/17b-count-wire.txt $OUT/18-server-log.txt

# ======== STEP 7: what a network engineer checks
run 19-wg-final home "wg show wg-home"
run 20-mtu home "ip link show wg-home"
run 21-ping-df-ok laptop "ping -c 1 -W 1 -M do -s 1392 10.1.0.10"
run 22-ping-df-big laptop "ping -c 1 -W 1 -M do -s 1393 10.1.0.10"
x home wireguard-go --version > $OUT/wg-version.txt 2>&1 || true

pkill -f "wireguard-go wg-"; pkill -f wglab; rm -rf /tmp/wglab-keys /tmp/wglab-cap.txt
for n in $NS; do ip netns del $n 2>/dev/null; done
echo done
