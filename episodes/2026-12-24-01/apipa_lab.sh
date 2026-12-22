#!/bin/bash
# lab: a laptop joins a LAN where nothing answers DHCP (router's DHCP server off)
ip netns del rtr 2>/dev/null; ip netns del lap 2>/dev/null
ip netns add rtr; ip netns add lap
ip link add eth0 netns lap type veth peer name lan0 netns rtr
ip -n rtr link set lan0 up; ip -n lap link set eth0 up; ip -n lap link set lo up
echo '$ sudo dhclient -v -1 eth0'
ip netns exec lap timeout 30 dhclient -v -1 -sf /bin/true -cf ./dh.conf -lf /tmp/lap.leases -pf /tmp/lap.pid eth0 2>&1 | grep -v -E "^$|Internet Systems|Copyright|All rights|For info|Listening|Sending on"
echo '$ sudo avahi-autoipd -D eth0'
ip netns exec lap avahi-autoipd --no-drop-root --no-chroot --script=./ll.action -D eth0 2>&1
sleep 15
echo '$ ip -br addr show eth0'
ip netns exec lap ip -br addr show eth0
echo '$ ip route'; ip netns exec lap ip route; echo '$ ping -c 1 1.1.1.1'
ip netns exec lap ping -c 1 -W 2 1.1.1.1 2>&1 | head -2
ip netns exec lap avahi-autoipd -k eth0 2>/dev/null; sleep 1
ip netns del rtr; ip netns del lap
