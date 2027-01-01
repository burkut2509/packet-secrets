#!/bin/bash
# Lab: BGP between ISPs — how separate networks (autonomous systems) tell each other what they can reach.
# ISP A (AS 64500) serves a laptop in 198.51.100.0/24. ISP B (AS 64501) hosts a web server in 203.0.113.0/24.
# ISP C (AS 64502) is a third network connected to both: A–B direct, A–C and C–B (a second way around).
# Links use 192.0.2.0/24 (/30s). ASNs and addresses are documentation ranges. FRRouting 8.4 (zebra + bgpd) per namespace.
# Every output in the video comes from here.
set -u
OUT=${1:-out}; rm -rf $OUT; mkdir -p $OUT
NS="laptop srv ispa ispb ispc"
for n in $NS; do pkill -f -- "-N $n( |$)" 2>/dev/null; ip netns del $n 2>/dev/null; done; sleep 1
for n in $NS; do ip netns add $n; ip -n $n link set lo up; done
x(){ ip netns exec "$@"; }
run(){ f=$1; n=$2; shift 2; echo "$n|$*" > $OUT/$f.cmd; x $n bash -c "$*" > $OUT/$f.txt 2>&1; echo "== $f ($n): $*"; cat $OUT/$f.txt; }
vty(){ f=$1; r=$2; c=$3; p=${4:-}; echo "$r|vtysh -c \"$c\"${p:+ | $p}" > $OUT/$f.cmd; if [ -n "$p" ]; then vtysh -N $r -c "$c" 2>&1 | bash -c "$p" > $OUT/$f.txt; else vtysh -N $r -c "$c" > $OUT/$f.txt 2>&1; fi; echo "== $f ($r): $c ${p:+| $p}"; cat $OUT/$f.txt; }
link(){ ip link add $2 netns $1 type veth peer name $4 netns $3; ip -n $1 link set $2 up; ip -n $3 link set $4 up; }
# ---- cables
link laptop eth0 ispa lan; link srv eth0 ispb lan
link ispa toB ispb toA; link ispa toC ispc toA; link ispc toB ispb toC
# ---- addresses
x laptop ip addr add 198.51.100.10/24 dev eth0; x laptop ip route add default via 198.51.100.1
x srv ip addr add 203.0.113.80/24 dev eth0; x srv ip route add default via 203.0.113.1
x ispa ip addr add 198.51.100.1/24 dev lan; x ispa ip addr add 192.0.2.1/30 dev toB; x ispa ip addr add 192.0.2.5/30 dev toC
x ispb ip addr add 203.0.113.1/24 dev lan; x ispb ip addr add 192.0.2.2/30 dev toA; x ispb ip addr add 192.0.2.10/30 dev toC
x ispc ip addr add 192.0.2.6/30 dev toA; x ispc ip addr add 192.0.2.9/30 dev toB
for r in ispa ispb ispc; do x $r sysctl -qw net.ipv4.ip_forward=1; done
# a tiny web server at ISP B
mkdir -p /tmp/bgpweb; echo "hello from ISP B" > /tmp/bgpweb/index.html
x srv bash -c "cd /tmp/bgpweb && nohup python3 -m http.server 80 >/dev/null 2>&1 &"

# ---- 1. the problem: cables and addresses, no routes between the ISPs
run 01-ping-before laptop "ping -c 3 -W 1 203.0.113.80"
run 02-route-before ispa "ip route"

# ---- 2. BGP: each ISP announces its own network to its neighbours (FRR default: eBGP needs a policy)
conf(){ r=$1; asn=$2; id=$3; shift 3
  mkdir -p /etc/frr/$r /var/run/frr/$r; chown -R frr:frr /etc/frr/$r /var/run/frr/$r
  echo "hostname $r" > /etc/frr/$r/zebra.conf; : > /etc/frr/$r/vtysh.conf; : > /etc/frr/$r/staticd.conf
  { echo "hostname $r"; echo "router bgp $asn"; echo " bgp router-id $id"
    while [ $# -gt 0 ]; do echo " neighbor $1 remote-as $2"; echo " neighbor $1 timers 3 9"; echo " neighbor $1 timers connect 5"; shift 2; done
    echo " address-family ipv4 unicast"; [ -n "${NET:-}" ] && echo "  network $NET"; echo " exit-address-family"; } > /etc/frr/$r/bgpd.conf
  chown frr:frr /etc/frr/$r/*.conf
  x $r /usr/lib/frr/zebra -d -N $r -f /etc/frr/$r/zebra.conf; sleep 1
  x $r /usr/lib/frr/staticd -d -N $r; x $r /usr/lib/frr/bgpd -d -N $r -f /etc/frr/$r/bgpd.conf; }
NET=198.51.100.0/24 conf ispa 64500 1.1.1.1 192.0.2.2 64501 192.0.2.6 64502
NET=203.0.113.0/24  conf ispb 64501 2.2.2.2 192.0.2.1 64500 192.0.2.9 64502
NET=             conf ispc 64502 3.3.3.3 192.0.2.5 64500 192.0.2.10 64501
run 00-config ispa "cat /etc/frr/ispa/bgpd.conf"
sleep 12
vty 03-summary-policy ispa "show bgp summary" "awk '/^Neighbor|^192/{print \$1,\$3,\$9,\$10,\$11}' | column -t"
run 04-ping-policy laptop "ping -c 2 -W 1 203.0.113.80"

# ---- 3. the fix: a policy (route-map) that says what to accept and send, on every router
for r in ispa ispb ispc; do
  nb=$(grep -o 'neighbor [0-9.]* remote' /etc/frr/$r/bgpd.conf | awk '{print $2}' | sort -u)
  args=(-c "conf t" -c "route-map ALLOW permit 10" -c "exit" -c "router bgp $(awk '/router bgp/{print $3}' /etc/frr/$r/bgpd.conf)" -c "address-family ipv4 unicast")
  for n in $nb; do args+=(-c "neighbor $n route-map ALLOW in" -c "neighbor $n route-map ALLOW out"); done
  vtysh -N $r "${args[@]}" >/dev/null
done
printf 'ispa|vtysh -c "conf t" -c "route-map ALLOW permit 10" -c "router bgp 64500" -c "neighbor 192.0.2.2 route-map ALLOW in" ...\n' > $OUT/05-fix.cmd; : > $OUT/05-fix.txt
vty 05b-config-fix ispa "show running-config" "grep -E 'route-map'"
sleep 8
vty 06-summary ispa "show bgp summary" "awk '/^Neighbor|^192/{print \$1,\$3,\$9,\$10,\$11}' | column -t"
vty 07-table ispa "show ip bgp" "grep -E '^ +Network|^[*]'"
run 08-ping-after laptop "ping -c 3 -W 1 203.0.113.80"
run 09-trace laptop "traceroute -n -q 1 -w 1 203.0.113.80"
run 10-curl laptop "curl -s http://203.0.113.80/"
vty 11-route ispa "show ip route bgp" "grep '^B'"

# ---- 4. failure: the direct A–B cable dies
x laptop ping -D -i 0.2 -c 100 -W 1 203.0.113.80 > $OUT/12-ping-cut-full.txt 2>&1 &
P=$!; sleep 4
echo "ispb|ip link set toA down" > $OUT/12-cut.cmd; x ispb ip link set toA down; : > $OUT/12-cut.txt
sleep 6
vty 13-table-cut ispa "show ip bgp" "grep -E '^ +Network|^[*]'"
run 14-trace-cut laptop "traceroute -n -q 1 -w 1 203.0.113.80"
wait $P
echo "laptop|ping -i 0.2 -c 100 203.0.113.80 | tail -2" > $OUT/12-ping-cut.cmd; tail -2 $OUT/12-ping-cut-full.txt > $OUT/12-ping-cut.txt; cat $OUT/12-ping-cut.txt
python3 - $OUT/12-ping-cut-full.txt > $OUT/12-gap.txt <<'PY'
import re,sys
t=[float(m[1]) for m in re.finditer(r"^\[(\d+\.\d+)\] \d+ bytes", open(sys.argv[1]).read(), re.M)]
print(round(max(b-a for a,b in zip(t,t[1:])),1))
PY
echo "gap: $(cat $OUT/12-gap.txt) s"
x ispb ip link set toA up; sleep 15
vty 14b-summary-back ispa "show bgp summary" "awk '/^Neighbor|^192/{print \$1,\$3,\$9,\$10,\$11}' | column -t"

# ---- 5. a route leak / hijack: ISP C starts announcing a more specific piece of ISP B's network
vtysh -N ispc -c "conf t" -c "ip route 203.0.113.0/25 blackhole" -c "router bgp 64502" -c "address-family ipv4 unicast" -c "network 203.0.113.0/25" >/dev/null
printf 'ispc|vtysh -c "conf t" -c "router bgp 64502" -c "address-family ipv4 unicast" -c "network 203.0.113.0/25"\n' > $OUT/15-leak.cmd; : > $OUT/15-leak.txt
vty 15b-config-leak ispc "show running-config" "grep -E '203.0.113'"
sleep 6
vty 16-table-leak ispa "show ip bgp" "grep -E '^ +Network|^[*]'"
run 17-trace-leak laptop "traceroute -n -q 1 -w 1 -m 4 203.0.113.80"
run 18-curl-leak laptop "curl -s -m 3 http://203.0.113.80/ || echo 'curl: no answer (timeout)'"
# ---- 6. the engineer's fix on ISP A: from C, never accept anything longer than /24
vtysh -N ispa -c "conf t" -c "ip prefix-list FROM-C seq 5 deny 0.0.0.0/0 ge 25" -c "ip prefix-list FROM-C seq 10 permit 0.0.0.0/0 le 24" \
  -c "router bgp 64500" -c "address-family ipv4 unicast" -c "neighbor 192.0.2.6 prefix-list FROM-C in" >/dev/null
vtysh -N ispa -c "clear bgp ipv4 unicast 192.0.2.6 soft in" >/dev/null
printf 'ispa|vtysh -c "conf t" -c "ip prefix-list FROM-C seq 5 deny 0.0.0.0/0 ge 25" -c "ip prefix-list FROM-C seq 10 permit 0.0.0.0/0 le 24" -c "router bgp 64500" -c "address-family ipv4 unicast" -c "neighbor 192.0.2.6 prefix-list FROM-C in"\n' > $OUT/19-filter.cmd; : > $OUT/19-filter.txt
sleep 4
vty 20-table-filtered ispa "show ip bgp" "grep -E '^ +Network|^[*]'"
vty 22-prefix-list ispa "show ip prefix-list FROM-C" "grep -m2 seq"
run 21-curl-fixed laptop "curl -s -m 3 http://203.0.113.80/ || echo 'curl: no answer (timeout)'"
run 21t-trace-filtered laptop "traceroute -n -q 1 -w 1 -m 4 203.0.113.80"
vty 23-route-b ispb "show ip bgp 203.0.113.0/25" "grep -E 'Paths|64502|best'"
# ---- 7. the real fix: ISP B never accepts pieces of its own network from anyone else
vtysh -N ispb -c "conf t" -c "ip prefix-list NOT-MINE seq 5 deny 203.0.113.0/24 le 32" -c "ip prefix-list NOT-MINE seq 10 permit 0.0.0.0/0 le 24" \
  -c "router bgp 64501" -c "address-family ipv4 unicast" -c "neighbor 192.0.2.9 prefix-list NOT-MINE in" -c "neighbor 192.0.2.1 prefix-list NOT-MINE in" >/dev/null
vtysh -N ispb -c "clear bgp ipv4 unicast * soft in" >/dev/null
printf 'ispb|vtysh -c "conf t" -c "ip prefix-list NOT-MINE seq 5 deny 203.0.113.0/24 le 32" -c "ip prefix-list NOT-MINE seq 10 permit 0.0.0.0/0 le 24" -c "router bgp 64501" -c "neighbor 192.0.2.9 prefix-list NOT-MINE in"\n' > $OUT/24-filter-b.cmd; : > $OUT/24-filter-b.txt
vty 24b-config-b ispb "show running-config" "grep -E 'NOT-MINE'"
sleep 5
vty 25-table-fixed ispa "show ip bgp" "grep -E '^ +Network|^[*]'"
run 26-trace-fixed laptop "traceroute -n -q 1 -w 1 203.0.113.80"
run 27-curl-ok laptop "curl -s http://203.0.113.80/"
vtysh -N ispa -c "show version" | head -1 > $OUT/frr-version.txt
for n in $NS; do pkill -f -- "-N $n( |$)" 2>/dev/null; done
x srv pkill -f http.server 2>/dev/null
for n in $NS; do ip netns del $n 2>/dev/null; done
echo LAB DONE
