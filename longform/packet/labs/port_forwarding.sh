#!/bin/bash
# Lab: port forwarding — reach a server inside your home from the internet, and what it exposes.
# LAN 192.168.1.0/24 on a Linux bridge in the router: laptop .10, pi .20 (home server: photo gallery on 80, SSH stand-in on 22)
# router WAN 203.0.113.2 -> "internet" router 203.0.113.1 -> friend's phone 198.51.100.25, a scanner 192.0.2.66
# The home router is a normal one: NAT (MASQUERADE) out, FORWARD policy DROP, LAN->WAN and replies allowed.
# Real commands; every output in the video comes from this script.
set -u
OUT=${1:-out}; rm -rf $OUT; mkdir -p $OUT
NS="router internet laptop pi phone scanner"
for n in $NS; do ip netns del $n 2>/dev/null; done; pkill -f "pflab" 2>/dev/null
for n in $NS; do ip netns add $n; ip -n $n link set lo up; mkdir -p /etc/netns/$n; echo "nameserver 192.168.1.1" > /etc/netns/$n/resolv.conf; done
x(){ ip netns exec "$@"; }
# ---- LAN
x router ip link add br0 type bridge; x router ip addr add 192.168.1.1/24 dev br0; x router ip link set br0 up
for h in laptop pi; do
  ip link add eth0 netns $h type veth peer name $h-p netns router
  x router ip link set $h-p master br0; x router ip link set $h-p up; x $h ip link set eth0 up
done
x laptop ip addr add 192.168.1.10/24 dev eth0; x pi ip addr add 192.168.1.20/24 dev eth0
for h in laptop pi; do x $h ip route add default via 192.168.1.1; done
# ---- WAN: home router <-> ISP/internet router; the phone and a scanner hang off the internet
ip link add wan0 netns router type veth peer name isp0 netns internet
x router ip addr add 203.0.113.2/24 dev wan0; x router ip link set wan0 up; x router ip route add default via 203.0.113.1
x internet ip addr add 203.0.113.1/24 dev isp0; x internet ip link set isp0 up
ip link add eth0 netns phone type veth peer name tophone netns internet
x internet ip addr add 198.51.100.1/24 dev tophone; x internet ip link set tophone up
x phone ip addr add 198.51.100.25/24 dev eth0; x phone ip link set eth0 up; x phone ip route add default via 198.51.100.1
ip link add eth0 netns scanner type veth peer name toscan netns internet
x internet ip addr add 192.0.2.1/24 dev toscan; x internet ip link set toscan up
x scanner ip addr add 192.0.2.66/24 dev eth0; x scanner ip link set eth0 up; x scanner ip route add default via 192.0.2.1
x internet sysctl -qw net.ipv4.ip_forward=1; x router sysctl -qw net.ipv4.ip_forward=1
# ---- a typical home router firewall
x router iptables -t nat -A POSTROUTING -o wan0 -j MASQUERADE
x router iptables -P FORWARD DROP
x router iptables -A FORWARD -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
x router iptables -A FORWARD -i br0 -o wan0 -j ACCEPT
x router iptables -A FORWARD -i br0 -o br0 -j ACCEPT   # LAN to LAN (bridged traffic is filtered too when br_netfilter is loaded)
x router dnsmasq --conf-file=/dev/null --pid-file=/tmp/dnsmasq-pflab.pid --interface=br0 --bind-interfaces --no-resolv \
  --address=/pi.home/192.168.1.20
# ---- services on the pi: photo gallery (80, logs every visitor), SSH stand-in (22)
x pi bash -c 'mkdir -p /tmp/pflab && echo "pi photo gallery" > /tmp/pflab/index.html && cd /tmp/pflab && exec -a pflab-web python3 -m http.server 80 > /tmp/pflab-web.log 2>&1 &'
x pi bash -c 'exec -a pflab-ssh python3 -c "import socket
s=socket.socket(); s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1); s.bind((\"0.0.0.0\", 22)); s.listen(8)
while True:
    c,_=s.accept(); c.sendall(b\"SSH-2.0-OpenSSH_9.6\r\n\"); c.close()" >/dev/null 2>&1 &'
sleep 2
# ======== STEP 1: inside works, outside does not
x laptop curl -sS -m 3 http://pi.home/ > $OUT/01_laptop_curl.txt 2>&1
x router ip -4 addr show wan0 > $OUT/01_router_wan.txt
x phone curl -sS -m 3 http://192.168.1.20/ > $OUT/01_phone_private.txt 2>&1
x internet ip route get 192.168.1.20 > $OUT/01_internet_route.txt 2>&1
x phone curl -sS -m 3 http://203.0.113.2/ > $OUT/01_phone_public.txt 2>&1
x router timeout 4 tcpdump -n -i wan0 -c 2 'tcp port 80' > $OUT/01_tcpdump_wan.txt 2>/dev/null & sleep 0.5
x phone curl -s -m 3 http://203.0.113.2/ >/dev/null 2>&1; sleep 2
# ======== STEP 2: the forward rule (DNAT) — public port 8080 -> pi:80 — but the firewall still drops it
x router iptables -t nat -A PREROUTING -i wan0 -p tcp --dport 8080 -j DNAT --to-destination 192.168.1.20:80
x router iptables -t nat -S PREROUTING > $OUT/02_dnat_rule.txt
x phone bash -c 'time curl -sS -m 4 http://203.0.113.2:8080/' > $OUT/02_phone_curl_dropped.txt 2>&1
x router iptables -L FORWARD -v -n > $OUT/02_forward_counters.txt
# ======== STEP 3: allow forwarded (DNAT) connections through FORWARD
x router iptables -A FORWARD -i wan0 -o br0 -p tcp -d 192.168.1.20 --dport 80 -m conntrack --ctstate DNAT -j ACCEPT
x router iptables -S FORWARD > $OUT/03_forward_rules.txt
x phone curl -sS -m 4 http://203.0.113.2:8080/ > $OUT/03_phone_curl.txt 2>&1
x phone bash -c 'exec 3<>/dev/tcp/203.0.113.2/8080; sleep 3' & HOLD=$!; sleep 1
x router conntrack -L -p tcp --dport 8080 > $OUT/03_conntrack.txt 2>/dev/null; wait $HOLD
x pi grep GET /tmp/pflab-web.log > $OUT/03_pi_weblog.txt
x pi timeout 4 tcpdump -n -i eth0 -c 2 'tcp port 80 and tcp[tcpflags] & tcp-syn != 0' > $OUT/03_tcpdump_pi.txt 2>/dev/null & sleep 0.5
x phone curl -s -m 3 http://203.0.113.2:8080/ >/dev/null 2>&1; sleep 2
# ======== STEP 4: from inside, the public address does not loop back (no hairpin NAT)
x laptop curl -sS -m 3 http://203.0.113.2:8080/ > $OUT/04_laptop_public.txt 2>&1
# ======== STEP 5: the risk — forward SSH and the whole internet can knock on it
x router iptables -t nat -A PREROUTING -i wan0 -p tcp --dport 2222 -j DNAT --to-destination 192.168.1.20:22
x router iptables -A FORWARD -i wan0 -o br0 -p tcp -d 192.168.1.20 --dport 22 -m conntrack --ctstate DNAT -j ACCEPT
x scanner bash -c 'for p in 22 80 2222 8080; do nc -zv -w 2 203.0.113.2 $p; done' > $OUT/05_scanner_scan.txt 2>&1
x scanner bash -c 'nc -w 2 203.0.113.2 2222 < /dev/null' > $OUT/05_scanner_banner.txt 2>&1
# fix: only the friend's address may use the SSH forward
x router iptables -D FORWARD -i wan0 -o br0 -p tcp -d 192.168.1.20 --dport 22 -m conntrack --ctstate DNAT -j ACCEPT
x router iptables -A FORWARD -i wan0 -o br0 -s 198.51.100.25 -p tcp -d 192.168.1.20 --dport 22 -m conntrack --ctstate DNAT -j ACCEPT
x scanner bash -c 'nc -zv -w 2 203.0.113.2 2222' > $OUT/05_scanner_after.txt 2>&1
x phone bash -c 'nc -zv -w 2 203.0.113.2 2222' > $OUT/05_phone_after.txt 2>&1
# ======== STEP 6: what a network engineer checks
x router iptables -t nat -v -S PREROUTING > $OUT/06_nat_counters.txt
x router iptables -v -S FORWARD > $OUT/06_forward_counters.txt
pkill -f pflab; for n in $NS; do ip netns del $n 2>/dev/null; done
echo done
