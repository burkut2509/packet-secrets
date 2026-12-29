#!/bin/bash
# Packet Secrets lab: one shared "air" of 200 Mbit/s. A one-radio extender (ns ext)
# has a single interface; everything it hears and everything it re-sends goes
# through one 200 Mbit/s budget (ifb0), like one radio on one channel.
set -e
cleanup(){ for n in air router ext laptop; do ip netns del $n 2>/dev/null || true; done; }
cleanup
for n in air router ext laptop; do ip netns add $n; done
ip netns exec air ip link add br0 type bridge; ip netns exec air ip link set br0 up
for n in router ext laptop; do
  ip link add v-$n type veth peer name a-$n
  ip link set v-$n netns $n; ip link set a-$n netns air
  ip netns exec air ip link set a-$n master br0 up
  ip netns exec $n ip link set v-$n up; ip netns exec $n ip link set lo up
done
ip netns exec router ip addr add 10.0.1.1/24 dev v-router
ip netns exec ext    ip addr add 10.0.1.2/24 dev v-ext
ip netns exec ext    ip addr add 10.0.2.1/24 dev v-ext
ip netns exec laptop ip addr add 10.0.2.2/24 dev v-laptop
ip netns exec router ip route add 10.0.2.0/24 via 10.0.1.2
ip netns exec laptop ip route add default via 10.0.2.1
ip netns exec ext sysctl -qw net.ipv4.ip_forward=1
ip netns exec ext sysctl -qw net.ipv4.conf.all.send_redirects=0
ip netns exec ext sysctl -qw net.ipv4.conf.v-ext.send_redirects=0
# the radio: one shared 200 Mbit/s budget for receive + transmit
ip netns exec ext ip link add ifb0 type ifb; ip netns exec ext ip link set ifb0 up
ip netns exec ext tc qdisc add dev ifb0 root handle 1: htb default 10
ip netns exec ext tc class add dev ifb0 parent 1: classid 1:10 htb rate 200mbit ceil 200mbit
ip netns exec ext tc qdisc add dev v-ext clsact
ip netns exec ext tc filter add dev v-ext ingress protocol all u32 match u32 0 0 action mirred egress redirect dev ifb0
ip netns exec ext tc filter add dev v-ext egress protocol all u32 match u32 0 0 action mirred egress redirect dev ifb0
ip netns exec ext iperf3 -s -D -1 -B 10.0.1.2 >/dev/null
ip netns exec laptop iperf3 -s -D -1 >/dev/null
sleep 1
echo '$ iperf3 router -> extender (1 hop on the air)'
ip netns exec router iperf3 -c 10.0.1.2 -t 8 -f m | grep receiver
sleep 1
echo '$ iperf3 router -> extender -> laptop (2 hops, same radio)'
ip netns exec router iperf3 -c 10.0.2.2 -t 8 -f m | grep receiver
cleanup
