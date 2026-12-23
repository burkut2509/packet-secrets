#!/usr/bin/env bash
# Real run: lab laptop uses a local DNS server (nx_server.py on 127.0.0.1:53) as its resolver.
cp /etc/resolv.conf /tmp/resolv.bak; echo "nameserver 127.0.0.1" > /etc/resolv.conf
python3 nx_server.py & P=$!; sleep 1
for n in routr.lab router.lab; do echo "\$ host $n"; host $n 2>&1; done
kill $P; cp /tmp/resolv.bak /etc/resolv.conf
