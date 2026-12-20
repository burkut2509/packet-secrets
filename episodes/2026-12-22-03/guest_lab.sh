#!/usr/bin/env bash
# Real lab: a home router with two networks. Home LAN 192.168.1.0/24 (laptop .23, printer .50) and guest Wi-Fi
# 192.168.50.0/24 (guest phone .20). Router rule: guest -> home LAN is dropped, guest -> internet allowed.
# Both networks leave through NAT on the router's one public address (198.51.100.2). ip.example (203.0.113.10)
# is a lab web server that answers with the source address it sees.
set -e
D=$(cd "$(dirname "$0")" && pwd)
cleanup(){ pkill -f "$D/ip_echo.py" 2>/dev/null; for n in guest laptop printer router net; do ip netns del $n 2>/dev/null; done; rm -rf /etc/netns/guest /etc/netns/laptop; }
trap cleanup EXIT
for n in guest laptop printer router net; do ip netns add $n; ip -n $n link set lo up; done
for n in guest laptop; do mkdir -p /etc/netns/$n; printf '192.168.1.50 printer\n203.0.113.10 ip.example\n' > /etc/netns/$n/hosts; done
ip -n router link add br0 type bridge; ip -n router addr add 192.168.1.1/24 dev br0; ip -n router link set br0 up
ip link add eth0 netns laptop type veth peer name p1 netns router; ip link add eth0 netns printer type veth peer name p2 netns router
ip -n router link set p1 master br0; ip -n router link set p2 master br0
ip link add wlan0 netns guest type veth peer name guest0 netns router
ip link add wan0 netns router type veth peer name eth0 netns net
ip -n laptop addr add 192.168.1.23/24 dev eth0; ip -n printer addr add 192.168.1.50/24 dev eth0
ip -n guest addr add 192.168.50.20/24 dev wlan0; ip -n router addr add 192.168.50.1/24 dev guest0
ip -n router addr add 198.51.100.2/24 dev wan0; ip -n net addr add 198.51.100.1/24 dev eth0; ip -n net addr add 203.0.113.10/32 dev lo
for p in "laptop eth0" "printer eth0" "router p1" "router p2" "guest wlan0" "router guest0" "router wan0" "net eth0"; do set -- $p; ip -n $1 link set $2 up; done
ip -n laptop route add default via 192.168.1.1; ip -n printer route add default via 192.168.1.1; ip -n guest route add default via 192.168.50.1
ip -n router route add default via 198.51.100.1
ip netns exec router sysctl -qw net.ipv4.ip_forward=1
ip netns exec router iptables -A FORWARD -i guest0 -o br0 -j DROP
ip netns exec router iptables -t nat -A POSTROUTING -o wan0 -j MASQUERADE
ip netns exec net python3 "$D/ip_echo.py" & sleep 2
X="env -u HTTPS_PROXY -u https_proxy -u HTTP_PROXY -u http_proxy -u NO_PROXY -u no_proxy"
echo '# guest phone (guest Wi-Fi)'
echo '$ ping -c 1 -W 1 printer'; ip netns exec guest ping -c 1 -W 1 printer | grep -E 'transmitted' || true
echo '$ curl ip.example'; ip netns exec guest $X curl -s ip.example
echo '# your laptop (home Wi-Fi)'
echo '$ ping -c 1 -W 1 printer'; ip netns exec laptop ping -c 1 -W 1 printer | grep -E 'transmitted'
echo '$ curl ip.example'; ip netns exec laptop $X curl -s ip.example
