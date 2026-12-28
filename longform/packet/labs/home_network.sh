#!/bin/bash
# Lab: a home network from scratch with Linux network namespaces.
# web (198.51.100.80) -- isp (203.0.113.1 / 198.51.100.1) -- router (WAN 203.0.113.2, LAN 192.168.1.1) -- br0 -- laptop, phone
# Real commands; every output in the video comes from this script (out/*.txt).
set -u
OUT=${1:-out}; mkdir -p $OUT
NS="web isp router laptop phone"
for n in $NS; do ip netns del $n 2>/dev/null; done; ip link del br0 2>/dev/null; pkill -f "dnsmasq.*lab" 2>/dev/null; pkill -f "http.server 80" 2>/dev/null
rm -f /var/lib/dhcp/dhclient*.leases /tmp/lab-laptop.leases /tmp/lab-phone.leases
for n in $NS; do ip netns add $n; ip -n $n link set lo up; mkdir -p /etc/netns/$n; : > /etc/netns/$n/resolv.conf; done  # dhclient writes resolv.conf per namespace, not the host
x(){ ip netns exec "$@"; }
# links
ip link add w0 netns web type veth peer name i1 netns isp
ip link add i0 netns isp type veth peer name wan0 netns router
x web ip addr add 198.51.100.80/24 dev w0; x web ip link set w0 up; x web ip route add default via 198.51.100.1
x isp ip addr add 198.51.100.1/24 dev i1; x isp ip addr add 203.0.113.1/24 dev i0; x isp ip link set i1 up; x isp ip link set i0 up
x isp sysctl -qw net.ipv4.ip_forward=1
x router ip addr add 203.0.113.2/24 dev wan0; x router ip link set wan0 up; x router ip route add default via 203.0.113.1
x router ip link add br0 type bridge; x router ip addr add 192.168.1.1/24 dev br0; x router ip link set br0 up
for h in laptop phone; do
  ip link add eth0 netns $h type veth peer name ${h}-p netns router
  x router ip link set ${h}-p master br0; x router ip link set ${h}-p up; x $h ip link set eth0 up
done
x phone ip link set eth0 address 02:00:00:00:00:22; x laptop ip link set eth0 address 02:00:00:00:00:11
x router sysctl -qw net.ipv4.ip_forward=1
# web server on the "internet"
x web bash -c 'cd /tmp && mkdir -p site && echo "Hello from 198.51.100.80" > site/index.html && cd site && nohup python3 -m http.server 80 >/dev/null 2>&1 &'
# DHCP + DNS on the router (dnsmasq)
x router dnsmasq --conf-file=/dev/null --pid-file=/tmp/dnsmasq-lab.pid --interface=br0 --bind-interfaces \
  --dhcp-range=192.168.1.100,192.168.1.150,12h --dhcp-option=3,192.168.1.1 --dhcp-option=6,192.168.1.1 \
  --address=/myserver.lab/198.51.100.80 --no-resolv --log-dhcp --log-facility=$PWD/$OUT/dnsmasq.log
sleep 1
step(){ echo "### $1" >> $OUT/all.txt; }
# 1. before: laptop has no IP
x laptop ip -br addr show eth0 > $OUT/01_noip.txt
# 2. DHCP with a capture of DORA on the router LAN
x router timeout 8 tcpdump -n -i br0 -l port 67 or port 68 > $OUT/02_dora.txt 2>/dev/null & sleep 1
x laptop dhclient -v -lf /tmp/lab-laptop.leases eth0 > $OUT/02_dhclient.txt 2>&1
x phone dhclient -lf /tmp/lab-phone.leases eth0 >/dev/null 2>&1; sleep 7
x laptop ip -br addr show eth0 > $OUT/03_laptop_ip.txt
x phone ip -br addr show eth0 > $OUT/03_phone_ip.txt
x laptop ip route > $OUT/03_route.txt
x laptop cat /etc/resolv.conf > $OUT/03_resolv.txt 2>/dev/null
# 3. no NAT yet: reach the web server?
x laptop curl -s -m 3 http://198.51.100.80/ > $OUT/04_nonat.txt 2>&1; echo "exit=$?" >> $OUT/04_nonat.txt
x isp timeout 5 tcpdump -n -i i0 -c 2 icmp > $OUT/04_nonat_isp.txt 2>/dev/null & sleep 1; x laptop ping -c 2 -W 1 198.51.100.80 > $OUT/04_nonat_ping.txt 2>&1; sleep 4
# 4. turn on NAT
x router iptables -t nat -A POSTROUTING -o wan0 -j MASQUERADE
x router iptables -t nat -S POSTROUTING > $OUT/05_nat_rule.txt
x isp timeout 6 tcpdump -n -i i0 -c 2 icmp > $OUT/05_nat_isp.txt 2>/dev/null & sleep 1
x laptop ping -c 2 -W 1 198.51.100.80 > $OUT/05_ping.txt 2>&1; sleep 5
x laptop curl -s -m 3 http://198.51.100.80/ > $OUT/05_curl.txt 2>&1
x phone curl -s -m 3 http://198.51.100.80/ >/dev/null 2>&1 &
x laptop curl -s -m 3 http://198.51.100.80/ >/dev/null 2>&1; sleep 1
x router conntrack -L -p tcp 2>/dev/null > $OUT/06_conntrack.txt; x router conntrack -L -p icmp 2>/dev/null >> $OUT/06_conntrack.txt
# 5. DNS
x laptop dig +noall +answer +stats myserver.lab > $OUT/07_dig.txt 2>&1
x laptop curl -s -m 3 http://myserver.lab/ > $OUT/07_curl_name.txt 2>&1
cp $OUT/dnsmasq.log $OUT/08_dnsmasq.log 2>/dev/null
echo done
