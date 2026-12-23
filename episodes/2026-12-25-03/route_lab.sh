#!/usr/bin/env bash
# Real run: two network namespaces. "isp" reaches a site network (203.0.113.0/24, documentation range) through "site".
# Removing the route by hand = what a BGP withdrawal does to every network at once.
ip netns del isp 2>/dev/null; ip netns del site 2>/dev/null
ip netns add isp; ip netns add site
ip link add eth1 type veth peer name eth0s
ip link set eth1 netns isp; ip link set eth0s netns site
ip -n isp addr add 10.0.0.1/30 dev eth1; ip -n site addr add 10.0.0.2/30 dev eth0s
ip -n site addr add 203.0.113.10/24 dev lo
for n in isp site; do ip -n $n link set lo up; done
ip -n isp link set eth1 up; ip -n site link set eth0s up
ip -n isp route add 203.0.113.0/24 via 10.0.0.2
run(){ echo "\$ $*"; ip netns exec isp "$@" 2>&1; }
run ip route show 203.0.113.0/24
echo "$ ping -c1 203.0.113.10"; ip netns exec isp ping -c1 -W1 203.0.113.10 2>&1 | grep -E "transmitted|unreachable"
run ip route del 203.0.113.0/24
echo "$ ping -c1 203.0.113.10"; ip netns exec isp ping -c1 -W1 203.0.113.10 2>&1 | grep -E "transmitted|unreachable"
ip netns del isp; ip netns del site
