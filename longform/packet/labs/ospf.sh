#!/bin/bash
# Lab: OSPF — how routers find paths, and what happens when the main link dies.
# Two offices: A (10.1.0.0/24, pcA .10) behind r1, B (10.2.0.0/24, pcB .10) behind r2.
# Main link r1 <-> r2 runs through a switch (namespace sw, bridge br0) on 10.0.12.0/24.
# Backup path r1 <-> r3 <-> r2 (10.0.13.0/24, 10.0.23.0/24), OSPF cost 100 per hop (a slow backup line).
# FRRouting 8.4 (zebra + ospfd) runs inside each router namespace (pathspace -N). Every output in the video comes from here.
set -u
OUT=${1:-out}; rm -rf $OUT; mkdir -p $OUT
NS="pcA pcB r1 r2 r3 sw"
for n in $NS; do pkill -f -- "-N $n " 2>/dev/null; ip netns del $n 2>/dev/null; done; sleep 1
for n in $NS; do ip netns add $n; ip -n $n link set lo up; done
x(){ ip netns exec "$@"; }
# run <file> <ns> <command...>: save the command (as typed on that machine) and its output
run(){ f=$1; n=$2; shift 2; echo "$n|$*" > $OUT/$f.cmd; x $n bash -c "$*" > $OUT/$f.txt 2>&1; echo "== $f ($n): $*"; cat $OUT/$f.txt; }
# vty <file> <router> <show command> [filter]: the filter is part of the command shown on screen
vty(){ f=$1; r=$2; c=$3; p=${4:-}; echo "$r|vtysh -c \"$c\"${p:+ | $p}" > $OUT/$f.cmd; if [ -n "$p" ]; then vtysh -N $r -c "$c" 2>&1 | bash -c "$p" > $OUT/$f.txt; else vtysh -N $r -c "$c" > $OUT/$f.txt 2>&1; fi; echo "== $f ($r): $c ${p:+| $p}"; cat $OUT/$f.txt; }
link(){ ip link add $2 netns $1 type veth peer name $4 netns $3; ip -n $1 link set $2 up; ip -n $3 link set $4 up; }
# ---- cables
link pcA eth0 r1 lan; link pcB eth0 r2 lan
link r1 to3 r3 to1; link r2 to3 r3 to2
link r1 to2 sw p1; link r2 to1 sw p2
x sw ip link add br0 type bridge; for p in p1 p2; do x sw ip link set $p master br0; done; x sw ip link set br0 up
# ---- addresses
x pcA ip addr add 10.1.0.10/24 dev eth0; x pcA ip route add default via 10.1.0.1
x pcB ip addr add 10.2.0.10/24 dev eth0; x pcB ip route add default via 10.2.0.1
x r1 ip addr add 10.1.0.1/24 dev lan;  x r1 ip addr add 10.0.12.1/24 dev to2; x r1 ip addr add 10.0.13.1/24 dev to3
x r2 ip addr add 10.2.0.1/24 dev lan;  x r2 ip addr add 10.0.12.2/24 dev to1; x r2 ip addr add 10.0.23.2/24 dev to3
x r3 ip addr add 10.0.13.3/24 dev to1; x r3 ip addr add 10.0.23.3/24 dev to2
for r in r1 r2 r3; do x $r sysctl -qw net.ipv4.ip_forward=1; done

# ---- 1. the problem: cables and addresses, but no routing
run 01-ping-before pcA "ping -c 3 -W 1 10.2.0.10"
run 02-route-before r1 "ip route"

# ---- 2. start OSPF on the three routers
id=0
for r in r1 r2 r3; do id=$((id+1))
  mkdir -p /etc/frr/$r /var/run/frr/$r; chown -R frr:frr /etc/frr/$r /var/run/frr/$r
  echo "hostname $r" > /etc/frr/$r/zebra.conf; : > /etc/frr/$r/vtysh.conf
  { echo "hostname $r"; echo "router ospf"; echo " ospf router-id $id.$id.$id.$id"; echo " network 10.0.0.0/8 area 0"
    [ $r != r3 ] && echo " passive-interface lan"
    for i in to3 to1 to2; do :; done; } > /etc/frr/$r/ospfd.conf
  case $r in r1) printf 'interface to3\n ip ospf cost 100\n' >> /etc/frr/$r/ospfd.conf;;
             r2) printf 'interface to3\n ip ospf cost 100\n' >> /etc/frr/$r/ospfd.conf;;
             r3) printf 'interface to1\n ip ospf cost 100\ninterface to2\n ip ospf cost 100\n' >> /etc/frr/$r/ospfd.conf;; esac
  chown frr:frr /etc/frr/$r/*.conf
  x $r /usr/lib/frr/zebra -d -N $r -f /etc/frr/$r/zebra.conf
  sleep 1
  x $r /usr/lib/frr/ospfd -d -N $r -f /etc/frr/$r/ospfd.conf
done
run 00-config r1 "cat /etc/frr/r1/ospfd.conf"
sleep 48   # adjacencies: hello 10 s, wait timer 40 s on broadcast links
vty 03-neighbors r1 "show ip ospf neighbor" "cut -c1-81"
vty 04-ospf-routes r1 "show ip route ospf" "grep '^O'"
run 05-route-after r1 "ip route"
vty 06-lsdb r1 "show ip ospf database" "grep -v '^ *$'"
run 07-ping-after pcA "ping -c 3 -W 1 10.2.0.10"
run 08-trace-main pcA "traceroute -n -q 1 -w 1 10.2.0.10"
vty 09-timers r1 "show ip ospf interface to2" "grep -E 'is up|Cost|Timer'"

# ---- 3. failure: the switch on the main link stops forwarding (both router ports stay UP)
x pcA ping -D -i 0.5 -c 120 -W 1 10.2.0.10 > $OUT/10-ping-fail-full.txt 2>&1 &
P=$!; sleep 5
echo "sw|ip link set br0 down" > $OUT/11-cut.cmd; x sw ip link set br0 down; date +%s.%N > $OUT/11-cut.t; : > $OUT/11-cut.txt
sleep 15
run 12-link-still-up r1 "ip -br link show to2"
vty 13-neighbor-during r1 "show ip ospf neighbor" "cut -c1-81"
wait $P
echo "pcA|ping -i 0.5 -c 120 10.2.0.10 | tail -2" > $OUT/10-ping-fail.cmd; tail -2 $OUT/10-ping-fail-full.txt > $OUT/10-ping-fail.txt; cat $OUT/10-ping-fail.txt
vty 14-neighbors-after r1 "show ip ospf neighbor" "cut -c1-81"
vty 15-routes-backup r1 "show ip route ospf" "grep '^O'"
run 16-trace-backup pcA "traceroute -n -q 1 -w 1 10.2.0.10"

# ---- 4. the fix an engineer makes: faster hellos on the main link (hello 1 s, dead 3 s, on both ends)
for r in r1 r2; do i=$([ $r = r1 ] && echo to2 || echo to1)
  vtysh -N $r -c "conf t" -c "interface $i" -c "ip ospf hello-interval 1" -c "ip ospf dead-interval 3" >/dev/null; done
printf 'r1|vtysh -c "conf t" -c "interface to2" -c "ip ospf hello-interval 1" -c "ip ospf dead-interval 3"\n' > $OUT/17-tune.cmd; : > $OUT/17-tune.txt
x sw ip link set br0 up
sleep 48
vty 18-timers-tuned r1 "show ip ospf interface to2" "grep -E 'is up|Cost|Timer'"
vty 19-neighbors-back r1 "show ip ospf neighbor" "cut -c1-81"
x pcA ping -D -i 0.5 -c 60 -W 1 10.2.0.10 > $OUT/20-ping-fail2-full.txt 2>&1 &
P=$!; sleep 5; x sw ip link set br0 down
wait $P
echo "pcA|ping -i 0.5 -c 60 10.2.0.10 | tail -2" > $OUT/20-ping-fail2.cmd; tail -2 $OUT/20-ping-fail2-full.txt > $OUT/20-ping-fail2.txt; cat $OUT/20-ping-fail2.txt
# measure the outage from the timestamps (largest gap between replies)
for f in 10 20; do python3 - "$OUT/$f-ping-fail"*-full.txt > $OUT/$f-gap.txt <<'EOF'
import re,sys
t=[float(m[1]) for m in re.finditer(r"^\[(\d+\.\d+)\] \d+ bytes", open(sys.argv[1]).read(), re.M)]
print(round(max(b-a for a,b in zip(t,t[1:])),1))
EOF
echo "gap $f: $(cat $OUT/$f-gap.txt) s"; done
vtysh -N r1 -c "show version" | head -1 > $OUT/frr-version.txt
for n in $NS; do pkill -f -- "-N $n " 2>/dev/null; done
for n in $NS; do ip netns del $n 2>/dev/null; done
echo LAB DONE
