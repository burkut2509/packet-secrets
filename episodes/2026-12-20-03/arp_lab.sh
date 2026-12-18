#!/usr/bin/env bash
# Real lab: a "phone" and a "router" on one link. The phone pings the router; tcpdump on the router records the ARP exchange,
# then the phone's neighbour (ARP) table shows the router's MAC.
set -e
trap 'pkill -f "tcpdump -i lan0" 2>/dev/null; for n in phone router; do ip netns del $n 2>/dev/null; done' EXIT
for n in phone router; do ip netns add $n; ip -n $n link set lo up; done
ip link add wlan0 netns phone address 02:50:68:6f:6e:65 type veth peer name lan0 netns router address 02:52:74:72:30:01
ip -n phone addr add 192.168.1.23/24 dev wlan0; ip -n router addr add 192.168.1.1/24 dev lan0
ip -n phone link set wlan0 up; ip -n router link set lan0 up; sleep 1
ip netns exec router tcpdump -i lan0 -nn -l arp 2>/dev/null > /tmp/arp_cap.txt & sleep 1
echo '$ ip neigh'; ip -n phone neigh show dev wlan0; echo '(empty)'
echo '$ ping -c1 192.168.1.1'; ip netns exec phone ping -c1 -W1 192.168.1.1 | sed -n 2p
sleep 1; pkill -f "tcpdump -i lan0"; sleep 0.5
echo '# heard on the link:'; cut -d' ' -f2- /tmp/arp_cap.txt
echo '$ ip neigh'; ip -n phone neigh show dev wlan0
