#!/usr/bin/env bash
# Real 5-hop network out of Linux namespaces; prints real traceroute output. Needs root, iproute2, traceroute, iptables.
set -e
N=(phone home isp core edge site)
NET=(192.168.1 100.64.7 198.51.100 203.0.113 192.0.2)   # link i joins N[i] (.2x) and N[i+1] (.1)
clean(){ for n in "${N[@]}"; do ip netns del ps_$n 2>/dev/null || true; done; }
clean; trap clean EXIT
for n in "${N[@]}"; do ip netns add ps_$n; ip -n ps_$n link set lo up; ip netns exec ps_$n sysctl -qw net.ipv4.ip_forward=1 net.ipv4.icmp_ratelimit=0 net.ipv4.conf.all.rp_filter=0; done
for i in 0 1 2 3 4; do a=ps_${N[$i]}; b=ps_${N[$((i+1))]}
  ip link add up$i netns $a type veth peer name dn$i netns $b
  ip -n $a addr add ${NET[$i]}.20/24 dev up$i; ip -n $b addr add ${NET[$i]}.1/24 dev dn$i
  ip -n $a link set up$i up; ip -n $b link set dn$i up
  ip -n $a route add default via ${NET[$i]}.1
  for j in 0 1 2 3 4; do [ $j -lt $i ] && ip -n $b route add ${NET[$j]}.0/24 via ${NET[$i]}.20 || true; done
done
# the "core" router forwards traffic but is configured not to answer expired probes
ip netns exec ps_core iptables -A OUTPUT -p icmp --icmp-type time-exceeded -j DROP
echo '$ traceroute -n -q 1 192.0.2.1'
ip netns exec ps_phone traceroute -n -q 1 -w 1 192.0.2.1
echo; echo '$ ping -c 1 -t 2 192.0.2.1'
ip netns exec ps_phone ping -n -c 1 -W 1 -t 2 192.0.2.1 || true
