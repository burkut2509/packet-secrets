#!/usr/bin/env bash
# Real lab: phone -> home router -> "internet" (a DNS server 203.0.113.53 and a web server 203.0.113.10 = shop.example,
# certificate from a lab CA). curl in the phone namespace times the four steps (DNS, TCP, TLS, first byte of the page).
# The phone's ~/.curlrc holds: -s -o /dev/null --cacert <lab CA> -w @steps (so the command fits one line on screen).
set -e
D=$(cd "$(dirname "$0")" && pwd); T=$(mktemp -d)
cleanup(){ pkill -f "$D/dns_ok.py" 2>/dev/null; pkill -f "$D/web_ok.py" 2>/dev/null; for n in phone router net; do ip netns del $n 2>/dev/null; done; rm -rf /etc/netns/phone; }
trap cleanup EXIT
openssl req -x509 -newkey rsa:2048 -nodes -keyout $T/ca.key -out $T/ca.pem -days 2 -subj "/CN=Lab CA" 2>/dev/null
openssl req -newkey rsa:2048 -nodes -keyout $T/s.key -out $T/s.csr -subj "/CN=shop.example" 2>/dev/null
printf 'subjectAltName=DNS:shop.example\n' > $T/ext
openssl x509 -req -in $T/s.csr -CA $T/ca.pem -CAkey $T/ca.key -CAcreateserial -out $T/s.pem -days 2 -extfile $T/ext 2>/dev/null
mkdir -p /etc/netns/phone; echo "nameserver 203.0.113.53" > /etc/netns/phone/resolv.conf
for n in phone router net; do ip netns add $n; ip -n $n link set lo up; done
ip link add wlan0 netns phone type veth peer name lan0 netns router
ip link add wan0 netns router type veth peer name eth0 netns net
ip -n phone addr add 192.168.1.23/24 dev wlan0; ip -n router addr add 192.168.1.1/24 dev lan0
ip -n router addr add 198.51.100.2/24 dev wan0; ip -n net addr add 198.51.100.1/24 dev eth0
ip -n net addr add 203.0.113.10/32 dev lo; ip -n net addr add 203.0.113.53/32 dev lo
for p in "phone wlan0" "router lan0" "router wan0" "net eth0"; do set -- $p; ip -n $1 link set $2 up; done
ip -n phone route add default via 192.168.1.1; ip -n router route add default via 198.51.100.1
ip -n net route add 192.168.1.0/24 via 198.51.100.2
ip netns exec router sysctl -qw net.ipv4.ip_forward=1
ip netns exec net python3 "$D/dns_ok.py" & ip netns exec net python3 "$D/web_ok.py" $T/s.pem $T/s.key & sleep 2
printf '%s' 'dns   %{time_namelookup} s\ntcp   %{time_connect} s\ntls   %{time_appconnect} s\npage  %{time_starttransfer} s  %{http_code}\n' > $T/steps
H=$T/home; mkdir -p $H; printf -- '--noproxy *\n-s\n-o /dev/null\n--cacert %s\n-w @%s\n' $T/ca.pem $T/steps > $H/.curlrc
echo '$ dig +short shop.example'; ip netns exec phone dig +short shop.example
echo '$ curl https://shop.example'; ip netns exec phone env -u HTTPS_PROXY -u https_proxy -u HTTP_PROXY -u http_proxy HOME=$H curl https://shop.example
