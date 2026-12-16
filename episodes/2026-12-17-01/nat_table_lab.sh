#!/usr/bin/env bash
# Real NAT router in a Linux namespace with a deliberately small connection table (200 entries).
# Fills it with idle flows, shows new connections failing, clears it (what a reboot does), shows them working.
OLD=$(cat /proc/sys/net/netfilter/nf_conntrack_max)
clean(){ echo $OLD > /proc/sys/net/netfilter/nf_conntrack_max; for n in lan rtr wan; do ip netns del ps_$n 2>/dev/null; done; }
clean; trap clean EXIT; set -e
for n in lan rtr wan; do ip netns add ps_$n; ip -n ps_$n link set lo up; done
ip link add l0 netns ps_lan type veth peer name l1 netns ps_rtr
ip link add w1 netns ps_rtr type veth peer name w0 netns ps_wan
ip -n ps_lan addr add 192.168.1.20/24 dev l0; ip -n ps_rtr addr add 192.168.1.1/24 dev l1
ip -n ps_rtr addr add 203.0.113.5/24 dev w1; ip -n ps_wan addr add 203.0.113.1/24 dev w0
ip -n ps_lan link set l0 up; ip -n ps_rtr link set l1 up; ip -n ps_rtr link set w1 up; ip -n ps_wan link set w0 up
ip -n ps_lan route add default via 192.168.1.1
R="ip netns exec ps_rtr"; $R sysctl -qw net.ipv4.ip_forward=1
$R iptables -t nat -A POSTROUTING -o w1 -j MASQUERADE
echo 200 > /proc/sys/net/netfilter/nf_conntrack_max
ip netns exec ps_lan ping -c1 -W1 203.0.113.1 >/dev/null && echo "# before: ping ok"
# echo server on the "internet" side, then 400 phone apps open a flow and keep it busy (replies both ways = "assured")
ip netns exec ps_wan python3 -c '
import socket
s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM); s.bind(("203.0.113.1",9999))
while True:
    d,a=s.recvfrom(64); s.sendto(d,a)' & SRV=$!
sleep 0.5
ip netns exec ps_lan python3 - <<'P'
import socket,time
for p in range(400):
    s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM); s.settimeout(0.05)
    s.bind(("192.168.1.20",20000+p))
    for _ in range(4):
        try: s.sendto(b"x",("203.0.113.1",9999)); s.recv(64); time.sleep(0.002)
        except OSError: break
    s.close()
P
kill $SRV 2>/dev/null; wait $SRV 2>/dev/null || true
set +e
echo "\$ conntrack -C"; $R conntrack -C
echo "\$ ping -c 1 203.0.113.1"; ip netns exec ps_lan ping -c1 -W1 203.0.113.1
echo "\$ conntrack -F"; $R conntrack -F 2>&1
echo "\$ ping -c 1 203.0.113.1"; ip netns exec ps_lan ping -c1 -W1 203.0.113.1
