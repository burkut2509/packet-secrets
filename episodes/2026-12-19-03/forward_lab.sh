#!/usr/bin/env bash
# Real lab: stranger -> internet -> home router (NAT + firewall) -> camera. Same check before and after one port-forward rule.
set -e; D=$(mktemp -d); cd $D
trap 'for n in out rtr cam; do ip netns pids $n 2>/dev/null | xargs -r kill 2>/dev/null; ip netns del $n 2>/dev/null; done' EXIT
for n in out rtr cam; do ip netns add $n; ip -n $n link set lo up; done
ip link add o0 netns out type veth peer name wan0 netns rtr; ip link add c0 netns cam type veth peer name lan0 netns rtr
ip -n out addr add 198.51.100.66/24 dev o0; ip -n rtr addr add 198.51.100.1/24 dev wan0; ip -n rtr addr add 203.0.113.7/32 dev wan0
ip -n cam addr add 192.168.1.50/24 dev c0; ip -n rtr addr add 192.168.1.1/24 dev lan0
for x in "out o0" "rtr wan0" "cam c0" "rtr lan0"; do set -- $x; ip -n $1 link set $2 up; done
ip -n out route add default via 198.51.100.1; ip -n cam route add default via 192.168.1.1
ip netns exec rtr sysctl -qw net.ipv4.ip_forward=1
ip netns exec rtr nft -f - <<N
table ip home {
 chain pre { type nat hook prerouting priority -100; }
 chain post { type nat hook postrouting priority 100; oifname "wan0" masquerade
 }
 chain inp { type filter hook input priority 0; iifname "wan0" ct state established,related accept; iifname "wan0" drop
 }
 chain through { type filter hook forward priority 0; policy drop; ct state established,related accept; iifname "lan0" accept; ct status dnat accept
 }
}
N
mkdir www; echo ok > www/index.html
(cd www && ip netns exec cam python3 -u -m http.server 80 > ../cam.log 2>&1 &) ; sleep 1
echo "# stranger, before"; echo '$ nc -zvw3 203.0.113.7 8080'; ip netns exec out nc -zvw3 203.0.113.7 8080 2>&1 || true
echo "# router"; echo '$ nft add rule ip home pre iifname wan0 tcp dport 8080 dnat to 192.168.1.50:80'
ip netns exec rtr nft add rule ip home pre iifname wan0 tcp dport 8080 dnat to 192.168.1.50:80
echo "# stranger, after"; echo '$ nc -zvw3 203.0.113.7 8080'; ip netns exec out nc -zvw3 203.0.113.7 8080 2>&1 || true
ip netns exec out curl --noproxy '*' -s http://203.0.113.7:8080/ >/dev/null; sleep .5
echo "# camera log"; grep GET cam.log
