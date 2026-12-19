#!/usr/bin/env bash
# Real lab: a laptop and a home router on one link. The router's DNS service is "hung" (it takes queries on
# port 53 but never answers), while the router still routes to a test server. Then the laptop asks a second,
# working DNS server. Lab names (laptop's /etc/netns hosts file): router = 192.168.1.1, dns2 = 10.0.0.53.
# working DNS server (a tiny dnslib resolver). All addresses are private / documentation ranges.
set -e
cleanup(){ pkill -f dns_hung.py 2>/dev/null; pkill -f dns_ok.py 2>/dev/null; for n in laptop router; do ip netns del $n 2>/dev/null; done; }
trap cleanup EXIT
D=$(cd "$(dirname "$0")" && pwd)
mkdir -p /etc/netns/laptop; printf '192.168.1.1 router\n10.0.0.53 dns2\n' > /etc/netns/laptop/hosts
for n in laptop router; do ip netns add $n; ip -n $n link set lo up; done
ip link add wlan0 netns laptop type veth peer name lan0 netns router
ip -n laptop addr add 192.168.1.23/24 dev wlan0; ip -n router addr add 192.168.1.1/24 dev lan0
ip -n router addr add 203.0.113.10/32 dev lo; ip -n router addr add 10.0.0.53/32 dev lo
ip -n laptop link set wlan0 up; ip -n router link set lan0 up
ip -n laptop route add default via 192.168.1.1; sleep 1
ip netns exec router python3 "$D/dns_hung.py" & ip netns exec router python3 "$D/dns_ok.py" & sleep 1.5
echo '$ ping -c1 203.0.113.10'; ip netns exec laptop ping -c1 203.0.113.10 | sed -n 2p
echo '$ dig example.com @router'; ip netns exec laptop dig example.com @router | grep -v '^$' || true
echo '$ dig +short example.com @dns2'; ip netns exec laptop dig +short example.com @dns2
