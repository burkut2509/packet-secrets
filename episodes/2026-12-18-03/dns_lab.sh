#!/usr/bin/env bash
# Real DNS lookup to a lab resolver, captured on the router in between (what a provider can see with plain DNS).
clean(){ kill $(jobs -p) 2>/dev/null; for n in ph rt rs; do ip netns del dn_$n 2>/dev/null; done; }
clean; trap clean EXIT
for n in ph rt rs; do ip netns add dn_$n; ip -n dn_$n link set lo up; done
ip link add p0 netns dn_ph type veth peer name p1 netns dn_rt; ip link add w1 netns dn_rt type veth peer name w0 netns dn_rs
ip -n dn_ph addr add 192.168.1.20/24 dev p0; ip -n dn_rt addr add 192.168.1.1/24 dev p1
ip -n dn_rt addr add 203.0.113.5/24 dev w1; ip -n dn_rs addr add 203.0.113.53/24 dev w0
ip -n dn_ph link set p0 up; ip -n dn_rt link set p1 up; ip -n dn_rt link set w1 up; ip -n dn_rs link set w0 up
ip -n dn_ph route add default via 192.168.1.1; ip -n dn_rs route add default via 203.0.113.5
ip netns exec dn_rt sysctl -qw net.ipv4.ip_forward=1
ip netns exec dn_rt iptables -t nat -A POSTROUTING -o w1 -j MASQUERADE
ip netns exec dn_rs python3 -c '
import time
from dnslib import RR,A,QTYPE
from dnslib.server import *
class R(BaseResolver):
    def resolve(s,q,h):
        r=q.reply(); r.add_answer(RR(q.q.qname,QTYPE.A,rdata=A("203.0.113.80"),ttl=300)); return r
DNSServer(R(),port=53,address="203.0.113.53",logger=DNSLogger(log="-request,-reply",prefix=False)).start_thread(); time.sleep(60)' >/dev/null 2>&1 &
sleep 1
ip netns exec dn_rt tcpdump -l -n -t -i w1 udp port 53 > /tmp/dn.txt 2>/dev/null & sleep 1
echo "\$ dig +short +noedns @203.0.113.53 clinic.example"; ip netns exec dn_ph dig +short +noedns @203.0.113.53 clinic.example
sleep 1; echo "\$ tcpdump -nt port 53"; cat /tmp/dn.txt
