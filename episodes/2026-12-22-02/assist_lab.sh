#!/usr/bin/env bash
# Real lab: phone -> Wi-Fi access point/router -> internet test server (203.0.113.20 = check.example).
# "Bad Wi-Fi" is made with a real firewall rule on the router that randomly drops 40% of the packets going back to the
# phone (iptables statistic match; tc netem is not available in this kernel). The phone keeps its link and its IP.
set -e
D=$(cd "$(dirname "$0")" && pwd)
cleanup(){ for n in phone ap net; do ip netns del $n 2>/dev/null; done; rm -rf /etc/netns/phone; }
trap cleanup EXIT
mkdir -p /etc/netns/phone; printf '203.0.113.20 check.example\n' > /etc/netns/phone/hosts
for n in phone ap net; do ip netns add $n; ip -n $n link set lo up; done
ip link add wlan0 netns phone type veth peer name lan0 netns ap
ip link add wan0 netns ap type veth peer name eth0 netns net
ip -n phone addr add 192.168.1.23/24 dev wlan0; ip -n ap addr add 192.168.1.1/24 dev lan0
ip -n ap addr add 198.51.100.2/24 dev wan0; ip -n net addr add 198.51.100.1/24 dev eth0; ip -n net addr add 203.0.113.20/32 dev lo
for p in "phone wlan0" "ap lan0" "ap wan0" "net eth0"; do set -- $p; ip -n $1 link set $2 up; done
ip -n phone route add default via 192.168.1.1; ip -n ap route add default via 198.51.100.1; ip -n net route add 192.168.1.0/24 via 198.51.100.2
ip netns exec ap sysctl -qw net.ipv4.ip_forward=1; sleep 1
echo '# Wi-Fi router: normal'
echo '$ ping -q -c 20 check.example'; ip netns exec phone ping -q -c 20 check.example | tail -2
ip netns exec ap iptables -A FORWARD -o lan0 -m statistic --mode random --probability 0.4 -j DROP
echo '# same router, random-drop rule on'
echo '$ ping -q -c 20 check.example'; ip netns exec phone ping -q -c 20 check.example | tail -2 || true
