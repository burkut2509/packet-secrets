#!/usr/bin/env bash
# Real connectivity check (the idea behind a phone's "connected, no internet") in Linux namespaces.
# phone -- router -- "internet" server that answers 204. Three states: working, login portal, provider line down.
clean(){ kill $P1 $P2 2>/dev/null; for n in ph rt wa; do ip netns del ck_$n 2>/dev/null; done; rm -rf /etc/netns/ck_ph; }
clean; trap clean EXIT
for n in ph rt wa; do ip netns add ck_$n; ip -n ck_$n link set lo up; done
ip link add p0 netns ck_ph type veth peer name p1 netns ck_rt; ip link add w1 netns ck_rt type veth peer name w0 netns ck_wa
ip -n ck_ph addr add 192.168.1.20/24 dev p0; ip -n ck_rt addr add 192.168.1.1/24 dev p1
ip -n ck_rt addr add 203.0.113.5/24 dev w1; ip -n ck_wa addr add 203.0.113.80/24 dev w0
ip -n ck_ph link set p0 up; ip -n ck_rt link set p1 up; ip -n ck_rt link set w1 up; ip -n ck_wa link set w0 up
ip -n ck_ph route add default via 192.168.1.1; ip -n ck_wa route add default via 203.0.113.5
ip netns exec ck_rt sysctl -qw net.ipv4.ip_forward=1
mkdir -p /etc/netns/ck_ph; echo "203.0.113.80 check.lab" > /etc/netns/ck_ph/hosts
srv(){ ip netns exec $1 python3 -c '
import sys
from http.server import *
class H(BaseHTTPRequestHandler):
    protocol_version="HTTP/1.1"
    def log_message(s,*a): pass
    def do_GET(s):
        if sys.argv[2]=="204": s.send_response(204)
        else: s.send_response(302); s.send_header("Location","http://login.hotel.lab"); s.send_header("Content-Length","0")
        s.end_headers()
HTTPServer(("0.0.0.0",int(sys.argv[1])),H).serve_forever()' $2 $3 & }
srv ck_wa 80 204; P1=$!; srv ck_rt 8080 302; P2=$!; sleep 1
ph="ip netns exec ck_ph"
echo "# 1 working"; echo "\$ curl -si check.lab"; $ph curl -si check.lab
echo "# 2 login portal: router redirects port 80 to its own page"
ip netns exec ck_rt iptables -t nat -A PREROUTING -i p1 -p tcp --dport 80 -j REDIRECT --to-ports 8080
echo "\$ curl -si check.lab"; $ph curl -si check.lab
ip netns exec ck_rt iptables -t nat -F
echo "# 3 provider line down (Wi-Fi side untouched)"; ip -n ck_wa link set w0 down
echo "\$ ping -c 1 192.168.1.1"; $ph ping -c1 -W1 192.168.1.1
echo "\$ curl -sS -m 3 check.lab"; $ph curl -sS -m 3 check.lab 2>&1
