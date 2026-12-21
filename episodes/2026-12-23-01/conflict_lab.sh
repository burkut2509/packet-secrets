#!/usr/bin/env bash
# Real lab: a home "router", a "laptop" and a "camera" on one switch (Linux bridge).
# The camera has a static IP 192.168.1.50; the laptop is then given the SAME IP.
# Shows: the laptop's duplicate-address check (arping -D) gets an answer from the camera's MAC,
# and the router's ARP entry for .50 flips between the two MACs.
set -e
cleanup(){ for n in router laptop camera sw; do ip netns del $n 2>/dev/null || true; done; }
trap cleanup EXIT; cleanup
for n in router laptop camera sw; do ip netns add $n; ip -n $n link set lo up; done
ip -n sw link add br0 type bridge; ip -n sw link set br0 up
mk(){ ip link add "$2" netns "$1" address "$3" type veth peer name "p-$1" netns sw; ip -n sw link set "p-$1" master br0 up; ip -n "$1" link set "$2" up; }
mk router lan0 02:00:00:00:00:01
mk laptop wlan0 02:00:00:aa:aa:aa
mk camera eth0 02:00:00:bb:bb:bb
ip -n router addr add 192.168.1.1/24 dev lan0
ip -n camera addr add 192.168.1.50/24 dev eth0
sleep 1.5
echo '# camera already uses 192.168.1.50'
echo '# laptop asks: is .50 free?'
echo '$ arping -D -c 2 192.168.1.50'
ip netns exec laptop arping -D -c 2 -w 3 -I wlan0 192.168.1.50 | grep -E 'reply|Received' || true
# now the laptop takes .50 anyway (static IP set by hand, no check)
ip -n laptop addr add 192.168.1.50/24 dev wlan0 nodad 2>/dev/null || ip -n laptop addr add 192.168.1.50/24 dev wlan0
sleep 0.5
echo '# router: who is .50 right now?'
ip netns exec camera arping -U -c 1 -I eth0 192.168.1.50 >/dev/null 2>&1 || true
ip netns exec router ping -c1 -W1 192.168.1.50 >/dev/null 2>&1 || true
echo '$ ip neigh show 192.168.1.50'
ip -n router neigh show 192.168.1.50
ip netns exec laptop arping -U -c 1 -I wlan0 192.168.1.50 >/dev/null 2>&1 || true
sleep 0.3
echo '# a moment later'
echo '$ ip neigh show 192.168.1.50'
ip -n router neigh show 192.168.1.50
