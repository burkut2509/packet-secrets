#!/bin/bash
# lab: home laptop + download server, link shaped to 500 Mbit/s (like a 500 Mbps plan)
ip netns del srv 2>/dev/null; ip netns del home 2>/dev/null
ip netns add srv; ip netns add home
ip link add veth-s netns srv type veth peer name veth-h netns home
ip -n srv addr add 10.0.0.1/24 dev veth-s; ip -n home addr add 10.0.0.2/24 dev veth-h
for n in srv home; do ip -n $n link set lo up; done
ip -n srv link set veth-s up; ip -n home link set veth-h up
ip netns exec srv tc qdisc add dev veth-s root tbf rate 500mbit burst 256kb latency 50ms
ip netns exec srv iperf3 -s -D -1; sleep 1
echo '$ iperf3 -c server -R -t 10'
ip netns exec home iperf3 -c 10.0.0.1 -R -t 10 | grep -E "receiver"
ip netns del srv; ip netns del home
