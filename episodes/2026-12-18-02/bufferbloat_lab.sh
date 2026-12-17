#!/usr/bin/env bash
# Real bufferbloat: PC -- router -- "internet", 5 Mbit/s upload line (tc tbf on the router).
# Same ping: idle / during an upload with a huge router queue / during an upload with a short queue.
clean(){ kill $(jobs -p) 2>/dev/null; for n in pc rt net; do ip netns del bb_$n 2>/dev/null; done; }
clean; trap clean EXIT
for n in pc rt net; do ip netns add bb_$n; ip -n bb_$n link set lo up; done
ip link add p0 netns bb_pc type veth peer name p1 netns bb_rt; ip link add w1 netns bb_rt type veth peer name w0 netns bb_net
ip -n bb_pc addr add 192.168.1.20/24 dev p0; ip -n bb_rt addr add 192.168.1.1/24 dev p1
ip -n bb_rt addr add 203.0.113.5/24 dev w1; ip -n bb_net addr add 203.0.113.1/24 dev w0
ip -n bb_pc link set p0 up; ip -n bb_rt link set p1 up; ip -n bb_rt link set w1 up; ip -n bb_net link set w0 up
ip -n bb_pc route add default via 192.168.1.1; ip -n bb_net route add default via 203.0.113.5
ip netns exec bb_rt sysctl -qw net.ipv4.ip_forward=1
for x in "pc p0" "rt p1" "rt w1" "net w0"; do set -- $x; ip netns exec bb_$1 ethtool -K $2 tso off gso off gro off >/dev/null 2>&1; done  # normal 1500-byte packets
PC="ip netns exec bb_pc"; RT="ip netns exec bb_rt"
ip netns exec bb_net python3 -c '
import socket,threading
s=socket.socket(); s.setsockopt(1,2,1); s.bind(("203.0.113.1",9000)); s.listen(9)
def r(c):
    while c.recv(65536): pass
while True:
    c,_=s.accept(); threading.Thread(target=r,args=(c,),daemon=True).start()' & 
sleep 0.5
up(){ $PC timeout $1 python3 -c '
import socket,threading,time
def f():
    s=socket.create_connection(("203.0.113.1",9000))
    while True: s.sendall(b"x"*65536)
for _ in range(4): threading.Thread(target=f,daemon=True).start()  # a photo backup with 4 connections
time.sleep(99)' 2>/dev/null & U=$!; }
p(){ echo "\$ ping -c1 203.0.113.1 | grep -o time=.*"; $PC ping -c1 -W5 203.0.113.1 | grep -o 'time=.*' | head -1; }
line(){ $RT tc qdisc del dev w1 root 2>/dev/null; $RT tc qdisc add dev w1 root tbf rate 5mbit burst 5k limit $1; }
line 300000; $PC ping -c2 203.0.113.1 >/dev/null
echo "# idle"; p; p
echo "# upload running, huge router queue (300 KB)"; up 14; sleep 9; p; p; $RT tc -s qdisc show dev w1
wait $U; sleep 1; line 15000
echo "# upload running, same 5 Mbit/s, short queue (15 KB)"; up 14; sleep 9; p; p; $RT tc -s qdisc show dev w1
