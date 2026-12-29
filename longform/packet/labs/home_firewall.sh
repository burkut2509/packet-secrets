#!/bin/bash
# Lab: build a home-server firewall — allow, drop, and why replies still get in (stateful firewall).
# LAN 192.168.1.0/24 on a Linux bridge: laptop .10 (yours), tv .50 (smart TV / guest device), pi .20 (home server)
# router .1 (dnsmasq DNS, NAT) -> wan 203.0.113.2 -> internet 203.0.113.1 (web/update server 198.51.100.80)
# The firewall runs ON the pi (iptables INPUT chain). Real commands; every output in the video comes from this script.
set -u
OUT=${1:-out}; rm -rf $OUT; mkdir -p $OUT
NS="router internet laptop tv pi"
for n in $NS; do ip netns del $n 2>/dev/null; done; pkill -f "dnsmasq.*fwlab" 2>/dev/null; pkill -f "http.server" 2>/dev/null; pkill -f "fwlab-listen" 2>/dev/null
for n in $NS; do ip netns add $n; ip -n $n link set lo up; mkdir -p /etc/netns/$n; echo "nameserver 192.168.1.1" > /etc/netns/$n/resolv.conf; done
x(){ ip netns exec "$@"; }
# ---- LAN switch (bridge inside the router) + devices
x router ip link add br0 type bridge; x router ip addr add 192.168.1.1/24 dev br0; x router ip link set br0 up
for h in laptop tv pi; do
  ip link add eth0 netns $h type veth peer name $h-p netns router
  x router ip link set $h-p master br0; x router ip link set $h-p up; x $h ip link set eth0 up
done
x laptop ip addr add 192.168.1.10/24 dev eth0; x tv ip addr add 192.168.1.50/24 dev eth0; x pi ip addr add 192.168.1.20/24 dev eth0
for h in laptop tv pi; do x $h ip route add default via 192.168.1.1; done
# ---- WAN + internet
ip link add wan0 netns router type veth peer name isp0 netns internet
x router ip addr add 203.0.113.2/24 dev wan0; x router ip link set wan0 up; x router ip route add default via 203.0.113.1
x internet ip addr add 203.0.113.1/24 dev isp0; x internet ip link set isp0 up; x internet ip addr add 198.51.100.80/24 dev lo
x router sysctl -qw net.ipv4.ip_forward=1; x router iptables -t nat -A POSTROUTING -o wan0 -j MASQUERADE
x internet bash -c 'mkdir -p /tmp/fwsite && echo "update list v42" > /tmp/fwsite/updates.txt && cd /tmp/fwsite && nohup python3 -m http.server 80 >/dev/null 2>&1 &'
x router dnsmasq --conf-file=/dev/null --pid-file=/tmp/dnsmasq-fwlab.pid --interface=br0 --bind-interfaces --no-resolv \
  --address=/updates.example/198.51.100.80 --address=/pi.home/192.168.1.20
# ---- services on the pi: a web page (80), and stand-in listeners on 22 (SSH) and 5432 (database)
x pi bash -c 'mkdir -p /tmp/pisite && echo "pi photo gallery" > /tmp/pisite/index.html && cd /tmp/pisite && nohup python3 -m http.server 80 >/dev/null 2>&1 &'
for port in 22 5432; do
  x pi nohup python3 -c "import socket,sys; sys.argv[0]='fwlab-listen'
s=socket.socket(); s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1); s.bind(('0.0.0.0', $port)); s.listen(8)
while True:
    c,_=s.accept(); c.close()" >/dev/null 2>&1 &
done
sleep 2
# ======== STEP 1: no firewall — what is open, and who can reach it?
x pi ss -ltn > $OUT/01_ss.txt
x pi iptables -S > $OUT/01_rules_empty.txt
x tv bash -c 'for p in 22 80 5432; do nc -zv -w 2 192.168.1.20 $p; done' > $OUT/01_tv_scan.txt 2>&1
# ======== STEP 2: allow-list on INPUT, default DROP (and forget about replies — the classic mistake)
x pi iptables -A INPUT -i lo -j ACCEPT
x pi iptables -A INPUT -p tcp --dport 80 -s 192.168.1.0/24 -j ACCEPT
x pi iptables -A INPUT -p tcp --dport 22 -s 192.168.1.10 -j ACCEPT
x pi iptables -P INPUT DROP
x pi iptables -S INPUT > $OUT/02_rules.txt
x tv bash -c 'for p in 22 80 5432; do nc -zv -w 2 192.168.1.20 $p; done' > $OUT/02_tv_scan.txt 2>&1
x laptop bash -c 'for p in 22 80 5432; do nc -zv -w 2 192.168.1.20 $p; done' > $OUT/02_laptop_scan.txt 2>&1
# the pi itself tries to check for updates: DNS and HTTP replies are dropped
x pi dig +time=2 +tries=1 updates.example > $OUT/03_pi_dig_broken.txt 2>&1
x pi bash -c 'time curl -sS -m 4 http://198.51.100.80/updates.txt' > $OUT/03_pi_curl_broken.txt 2>&1
x pi iptables -L INPUT -v -n > $OUT/03_counters_broken.txt
x pi timeout 4 tcpdump -n -i eth0 -c 2 'tcp port 80 and src host 198.51.100.80' > $OUT/03_tcpdump_replies.txt 2>/dev/null & sleep 0.5
x pi curl -s -m 3 http://198.51.100.80/updates.txt >/dev/null 2>&1; sleep 2
# ======== STEP 3: the stateful rule — accept packets that belong to a connection we already allowed
x pi iptables -I INPUT 1 -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
x pi iptables -S INPUT > $OUT/04_rules_stateful.txt
x pi dig +time=2 +tries=1 +noall +answer updates.example > $OUT/04_pi_dig.txt 2>&1
x pi curl -sS -m 4 http://updates.example/updates.txt > $OUT/04_pi_curl.txt 2>&1
# show the connection-tracking entry while a connection is open
x pi bash -c 'exec 3<>/dev/tcp/198.51.100.80/80; sleep 3' & HOLD=$!; sleep 1
x pi conntrack -L -p tcp --dport 80 > $OUT/04_conntrack.txt 2>/dev/null; wait $HOLD
# the tv still cannot open a NEW connection to the database or SSH
x tv bash -c 'for p in 22 5432; do nc -zv -w 2 192.168.1.20 $p; done' > $OUT/04_tv_scan.txt 2>&1
# ======== STEP 4: DROP vs REJECT — what the other side sees
x tv bash -c 'time nc -zv -w 3 192.168.1.20 5432' > $OUT/05_drop_time.txt 2>&1
x pi iptables -A INPUT -p tcp --dport 5432 -j REJECT --reject-with tcp-reset
x tv bash -c 'time nc -zv -w 3 192.168.1.20 5432' > $OUT/05_reject_time.txt 2>&1
x pi iptables -D INPUT -p tcp --dport 5432 -j REJECT --reject-with tcp-reset
# ======== STEP 5: what a network engineer checks
x pi iptables -L INPUT -v -n --line-numbers > $OUT/06_counters.txt
x pi iptables -S INPUT > $OUT/06_final_rules.txt
pkill -f fwlab-listen; pkill -f http.server; pkill -f dnsmasq-fwlab
echo done
