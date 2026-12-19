#!/usr/bin/env bash
# Real lab: (1) a "router admin page" with a self-signed certificate for 192.168.1.1, checked by a client that
# verifies certificates like a browser; (2) an "old device" that only speaks TLS 1.0, refused by a modern client.
# Lab hostnames: /etc/hosts maps router -> 127.0.0.2 and old-ap -> 127.0.0.3.
set -e
D=$(mktemp -d); cd "$D"
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -keyout k.pem -out c.pem -days 30 \
  -subj "/CN=192.168.1.1" -addext "subjectAltName=IP:192.168.1.1" 2>/dev/null
openssl s_server -accept 127.0.0.2:443 -key k.pem -cert c.pem -www -quiet >/dev/null 2>&1 & S1=$!
openssl s_server -accept 127.0.0.3:443 -key k.pem -cert c.pem -www -quiet -tls1 -cipher 'DEFAULT:@SECLEVEL=0' >/dev/null 2>&1 & S2=$!
sleep 1
echo '$ openssl s_client router:443'
echo | openssl s_client router:443 2>&1 | grep -E 'verify error|self-signed|Verify return' | head -3 || true
echo '$ openssl s_client old-ap:443'
echo | openssl s_client old-ap:443 2>&1 | grep -iE 'alert|error|unsupported|no protocols' | head -3 || true
kill $S1 $S2
