#!/bin/bash
# Lab: what really happens in a DNS lookup — recursive resolver, root, TLD, authoritative.
# A private mini-internet in network namespaces, with real DNS software:
#   laptop   192.0.2.10    (stub resolver: /etc/resolv.conf -> 192.0.2.53)
#   resolver 192.0.2.53    (Unbound, recursive, knows only the root server's address)
#   root     198.51.100.1  (BIND, authoritative for "."   -> delegates "test." to the TLD server)
#   tld      198.51.100.2  (BIND, authoritative for "test." -> delegates "packetsecrets.test." to ns1)
#   ns1      198.51.100.3  (BIND, authoritative for "packetsecrets.test.")
#   web      203.0.113.80  (tiny web server: www.packetsecrets.test)
# A router namespace "inet" joins the three documentation networks. ".test" is a reserved TLD (RFC 2606).
# Real commands; every output in the video comes from this script.
set -u
OUT=${1:-out}; rm -rf $OUT; mkdir -p $OUT; OUT=$(cd $OUT; pwd)
W=/tmp/dnslab; rm -rf $W; mkdir -p $W
NS="inet laptop resolver root tld ns1 web"
pkill -f "named -c $W" 2>/dev/null; pkill -f "unbound -c $W" 2>/dev/null; pkill -f dnslab-web 2>/dev/null; sleep 0.5
for n in $NS; do ip netns del $n 2>/dev/null; done
for n in $NS; do ip netns add $n; ip -n $n link set lo up; mkdir -p /etc/netns/$n; echo "nameserver 192.0.2.53" > /etc/netns/$n/resolv.conf; done
x(){ ip netns exec "$@"; }
# ---- router "inet" with one leg per network
x inet ip link add br-home type bridge; x inet ip link add br-dns type bridge; x inet ip link add br-web type bridge
x inet ip addr add 192.0.2.1/24 dev br-home; x inet ip addr add 198.51.100.254/24 dev br-dns; x inet ip addr add 203.0.113.1/24 dev br-web
for b in br-home br-dns br-web; do x inet ip link set $b up; done
x inet sysctl -qw net.ipv4.ip_forward=1
plug(){ # host bridge addr gw
  ip link add eth0 netns $1 type veth peer name $1-p netns inet
  x inet ip link set $1-p master $2; x inet ip link set $1-p up
  x $1 ip addr add $3/24 dev eth0; x $1 ip link set eth0 up; x $1 ip route add default via $4
}
plug laptop br-home 192.0.2.10 192.0.2.1;    plug resolver br-home 192.0.2.53 192.0.2.1
plug root br-dns 198.51.100.1 198.51.100.254; plug tld br-dns 198.51.100.2 198.51.100.254; plug ns1 br-dns 198.51.100.3 198.51.100.254
plug web br-web 203.0.113.80 203.0.113.1
# ---- zones
mkdir -p $W/root $W/tld $W/ns1
cat > $W/root/db <<'EOF'
$TTL 86400
.                 IN SOA a.root-servers.test. admin.root. 1 3600 600 86400 300
.                 IN NS  a.root-servers.test.
a.root-servers.test. IN A 198.51.100.1
test.             IN NS  ns.nic.test.
ns.nic.test.      IN A   198.51.100.2
EOF
cat > $W/tld/db <<'EOF'
$TTL 86400
test.             IN SOA ns.nic.test. admin.nic.test. 1 3600 600 86400 300
test.             IN NS  ns.nic.test.
ns.nic.test.      IN A   198.51.100.2
packetsecrets.test. IN NS ns1.packetsecrets.test.
ns1.packetsecrets.test. IN A 198.51.100.3
EOF
cat > $W/ns1/db <<'EOF'
$TTL 300
packetsecrets.test. IN SOA ns1.packetsecrets.test. admin.packetsecrets.test. 1 3600 600 86400 60
packetsecrets.test. IN NS  ns1.packetsecrets.test.
ns1               IN A     198.51.100.3
www               IN A     203.0.113.80
shop              IN A     203.0.113.81
EOF
for s in root:.:198.51.100.1 tld:test:198.51.100.2 ns1:packetsecrets.test:198.51.100.3; do
  IFS=: read n z a <<< "$s"
  cat > $W/$n/named.conf <<EOF
options { directory "$W/$n"; listen-on { $a; }; listen-on-v6 { none; }; recursion no; pid-file "$W/$n/pid";
  session-keyfile "$W/$n/sk"; dnssec-validation no; };
controls { };
zone "$z" { type primary; file "$W/$n/db"; };
EOF
  x $n named -c $W/$n/named.conf -u root
done
# ---- recursive resolver: Unbound, given only the root server's address (its "root hints")
cat > $W/hints <<'EOF'
.                    3600000 IN NS a.root-servers.test.
a.root-servers.test. 3600000 IN A  198.51.100.1
EOF
cat > $W/unbound.conf <<EOF
server:
  interface: 192.0.2.53
  access-control: 192.0.2.0/24 allow
  do-ip6: no
  username: ""
  chroot: ""
  directory: "$W"
  pidfile: "$W/unbound.pid"
  root-hints: "$W/hints"
  module-config: "iterator"
  qname-minimisation: yes
  local-zone: "test." nodefault   # .test is reserved, so Unbound blocks it by default; our lab owns it
  use-syslog: no
  logfile: "$W/unbound.log"
  verbosity: 1
  discard-timeout: 0     # answer the client (SERVFAIL) instead of silently dropping a slow query
EOF
x resolver unbound -c $W/unbound.conf
x web bash -c "mkdir -p $W/www && echo 'Welcome to packetsecrets.test (203.0.113.80)' > $W/www/index.html && cd $W/www && exec -a dnslab-web python3 -m http.server 80 > $W/web.log 2>&1 &"
sleep 2
cd $OUT
# ======== STEP 1: the laptop only knows one address
x laptop cat /etc/resolv.conf > 01_resolv_conf.txt
# ======== STEP 2: one question, one answer — and a slow first time
x resolver timeout 6 tcpdump -n -t -i eth0 -l 'udp port 53' > 02_tcpdump_resolver.txt 2>/dev/null & sleep 1
x laptop dig +nocmd +noedns +noquestion www.packetsecrets.test > 02_dig_first.txt
sleep 1; wait
# ======== STEP 3: walk the chain by hand, like the resolver did (no recursion asked)
x laptop dig @198.51.100.1 www.packetsecrets.test +norecurse +nocmd +noedns +noquestion +nostats > 03_dig_root.txt
x laptop dig @198.51.100.2 www.packetsecrets.test +norecurse +nocmd +noedns +noquestion +nostats > 03_dig_tld.txt
x laptop dig @198.51.100.3 www.packetsecrets.test +norecurse +nocmd +noedns +noquestion +nostats > 03_dig_ns1.txt
# ======== STEP 4: ask again — the cache answers
sleep 3
x laptop dig +nocmd +noedns +noquestion www.packetsecrets.test > 04_dig_second.txt
x resolver timeout 4 tcpdump -n -t -i eth0 -l 'udp port 53' > 04_tcpdump_resolver.txt 2>/dev/null & sleep 1
x laptop dig +noall +answer www.packetsecrets.test > 04_dig_answer_only.txt
sleep 1; wait
# ======== STEP 5: failures — a typo (NXDOMAIN) and a dead authoritative server (SERVFAIL)
x laptop dig +nocmd +noedns +noquestion wwww.packetsecrets.test > 05_dig_typo.txt
pkill -f "named -c $W/ns1/named.conf"; sleep 1
x laptop dig shop.packetsecrets.test > 05_dig_servfail_default.txt 2>&1
x laptop dig +nocmd +noedns +noquestion +tries=1 +timeout=60 shop.packetsecrets.test > 05_dig_servfail.txt 2>&1
x laptop dig +noall +answer www.packetsecrets.test > 05_dig_www_cached.txt
# ======== STEP 6: the name finally does its job
x laptop curl -sS -m 3 http://www.packetsecrets.test/ > 06_curl.txt 2>&1
x laptop dig +short www.packetsecrets.test > 06_dig_short.txt
# ---- clean up
pkill -f "named -c $W" ; pkill -f "unbound -c $W"; pkill -f dnslab-web
for n in $NS; do ip netns del $n; done
ls $OUT
