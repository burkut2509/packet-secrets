#!/bin/bash
# Lab: the MTU black hole — small pages load, big downloads hang, because a "too big" ICMP message is blocked.
# laptop 192.168.1.10 — home router (LAN 192.168.1.1, WAN 198.51.100.2, NAT) — ISP router (198.51.100.1 / 203.0.113.1) — web server 203.0.113.80
# The home<->ISP link is where PPPoE or a VPN would shrink the MTU; we set it to 1400 like such a line.
# Real commands; every output in the video comes from this script. Usage: mtu_blackhole.sh <outdir>
set -u
OUT=${1:-out}; rm -rf $OUT; mkdir -p $OUT
NS="laptop home isp server"
pkill -f "mtulab-web" 2>/dev/null
for n in $NS; do ip netns del $n 2>/dev/null; done
for n in $NS; do ip netns add $n; ip -n $n link set lo up; mkdir -p /etc/netns/$n; echo "nameserver 192.168.1.1" > /etc/netns/$n/resolv.conf; done
x(){ ip netns exec "$@"; }
run(){ f=$1; n=$2; shift 2; echo "$n|$*" > $OUT/$f.cmd; x $n bash -c "$*" > $OUT/$f.txt 2>&1; echo "== $f ($n): $*"; cat $OUT/$f.txt; }
link(){ ip link add $2 netns $1 type veth peer name $4 netns $3; ip -n $1 link set $2 up; ip -n $3 link set $4 up; }
link laptop eth0 home lan0;  link home wan0 isp to-home;  link isp to-server server eth0
x laptop ip addr add 192.168.1.10/24 dev eth0; x laptop ip route add default via 192.168.1.1
x home ip addr add 192.168.1.1/24 dev lan0; x home ip addr add 198.51.100.2/24 dev wan0; x home ip route add default via 198.51.100.1
x isp ip addr add 198.51.100.1/24 dev to-home; x isp ip addr add 203.0.113.1/24 dev to-server
x server ip addr add 203.0.113.80/24 dev eth0; x server ip route add default via 203.0.113.1
for n in home isp; do x $n sysctl -qw net.ipv4.ip_forward=1; done
x home iptables -t nat -A POSTROUTING -o wan0 -j MASQUERADE
# real NICs send wire-sized packets; turn off veth segmentation offload so tcpdump shows what a real wire carries
for p in "laptop eth0" "home lan0" "home wan0" "isp to-home" "isp to-server" "server eth0"; do set -- $p; x $1 ethtool -K $2 tso off gso off gro off >/dev/null 2>&1; done
# ---- the web server: a small page and a big photo
x server bash -c 'mkdir -p /tmp/mtulab && cd /tmp/mtulab && printf "<h1>hello</h1>\n" > index.html && head -c 300000 /dev/urandom > photo.jpg && exec -a mtulab-web python3 -m http.server 80 > /dev/null 2>&1 &'
sleep 1.5
CURL='curl -s -o /dev/null -m 6 -w "%{http_code}  %{size_download} bytes  %{time_total}s\n"'
# ======== STEP 1: a normal 1500 line — everything works
run 01-mtu-links home "ip link show lan0 | head -1; ip link show wan0 | head -1"
run 02-curl-small laptop "$CURL http://203.0.113.80/index.html"
run 03-curl-big laptop "$CURL http://203.0.113.80/photo.jpg"
# ======== STEP 2: the WAN link becomes a PPPoE/VPN-sized line: MTU 1400
x home ip link set wan0 mtu 1400; x isp ip link set to-home mtu 1400
echo "home|ip link set wan0 mtu 1400" > $OUT/04-set-mtu.cmd; x home ip link show wan0 | head -1 > $OUT/04-set-mtu.txt
FL(){ x laptop ip route flush cache; x server ip route flush cache; }   # forget any learned path MTU before each test
FL
# the first big download over the smaller line — capture what the ISP router sends back to the server
echo "isp|tcpdump -n -i to-server -c 2 icmp" > $OUT/05-tcpdump-icmp.cmd
x isp timeout 6 tcpdump -n -l -i to-server -c 2 icmp > $OUT/05-tcpdump-icmp.txt 2>&1 & sleep 1
run 06-curl-big-pmtud laptop "$CURL http://203.0.113.80/photo.jpg"; wait
run 07-server-route server "ip route get 198.51.100.2"
# ======== STEP 3: the server's firewall drops ALL ICMP ("ping is dangerous") — the black hole
x server iptables -A INPUT -p icmp -j DROP
echo "server|iptables -A INPUT -p icmp -j DROP" > $OUT/10-block-icmp.cmd; : > $OUT/10-block-icmp.txt
FL
run 11-curl-small-bh laptop "$CURL http://203.0.113.80/index.html"
run 12-curl-big-bh laptop "$CURL http://203.0.113.80/photo.jpg"
sleep 2
echo "server|tcpdump -n -i eth0 -c 3 icmp" > $OUT/13-tcpdump-server-icmp.cmd
x server timeout 8 tcpdump -n -l -i eth0 -c 3 icmp > $OUT/13-tcpdump-server-icmp.txt 2>&1 & sleep 1
x laptop bash -c "$CURL http://203.0.113.80/photo.jpg" > /dev/null; wait
FL
run 14-server-drops server "iptables -L INPUT -v -n"
run 15-server-route-bh server "ip route get 198.51.100.2"
FL
# ======== STEP 4: what the laptop's handshake promised — MSS 1460
echo "server|tcpdump -n -i eth0 -c 1 'tcp[tcpflags] & tcp-syn != 0 and dst port 80'" > $OUT/16-syn-mss-before.cmd
x server timeout 6 tcpdump -n -l -i eth0 -c 1 'tcp[tcpflags] & tcp-syn != 0 and dst port 80' > $OUT/16-syn-mss-before.txt 2>&1 & sleep 1
x laptop bash -c "$CURL http://203.0.113.80/index.html" > /dev/null; wait
# ======== STEP 5: fix on OUR router — MSS clamping (the server stays broken)
echo "home|iptables -t mangle -A FORWARD -p tcp --tcp-flags SYN,RST SYN -j TCPMSS --clamp-mss-to-pmtu" > $OUT/17-clamp.cmd
x home iptables -t mangle -A FORWARD -p tcp --tcp-flags SYN,RST SYN -j TCPMSS --clamp-mss-to-pmtu > $OUT/17-clamp.txt 2>&1
FL
echo "server|tcpdump -n -i eth0 -c 1 'tcp[tcpflags] & tcp-syn != 0 and dst port 80'" > $OUT/18-syn-mss-after.cmd
x server timeout 6 tcpdump -n -l -i eth0 -c 1 'tcp[tcpflags] & tcp-syn != 0 and dst port 80' > $OUT/18-syn-mss-after.txt 2>&1 & sleep 1
x laptop bash -c "$CURL http://203.0.113.80/index.html" > /dev/null; wait
FL
run 19-curl-big-clamp laptop "$CURL http://203.0.113.80/photo.jpg"
run 20-clamp-counter home "iptables -t mangle -L FORWARD -v -n"
# ======== STEP 6: the other fix — the server lets "fragmentation needed" in (what its admin should do)
x home iptables -t mangle -F FORWARD
x server iptables -I INPUT -p icmp --icmp-type fragmentation-needed -j ACCEPT
echo "server|iptables -I INPUT -p icmp --icmp-type fragmentation-needed -j ACCEPT" > $OUT/21-allow-fragneeded.cmd; : > $OUT/21-allow-fragneeded.txt
FL
run 22-curl-big-allowed laptop "$CURL http://203.0.113.80/photo.jpg"
run 23-server-route-ok server "ip route get 198.51.100.2"
run 24-server-input server "iptables -L INPUT -v -n"
# ======== STEP 7: what a network engineer checks — find the path MTU with "don't fragment" pings
FL
run 25-ping-df laptop "ping -c 2 -M do -s 1472 203.0.113.1"
FL
run 26-ping-fit laptop "ping -c 2 -M do -s 1372 203.0.113.1"
FL
run 27-ping-over laptop "ping -c 1 -M do -s 1373 203.0.113.1"
run 28-ping-server laptop "ping -c 2 -W 1 203.0.113.80"
for f in $OUT/*.txt; do sed -i 's/\s\+$//' $f; done
echo LAB DONE
