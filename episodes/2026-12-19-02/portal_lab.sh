#!/usr/bin/env bash
# Real lab: a "hotel" gateway that redirects every web request to its login page until you log in.
# Port 80 gets a 302 to the portal; port 443 reaches the portal too, but it cannot present bank.example's certificate.
set -e; D=$(mktemp -d); cd $D
trap 'for n in guest gw; do ip netns pids $n 2>/dev/null | xargs -r kill 2>/dev/null; ip netns del $n 2>/dev/null; done; rm -rf /etc/netns/guest' EXIT
for n in guest gw; do ip netns add $n; ip -n $n link set lo up; done
ip link add g0 netns guest type veth peer name wifi0 netns gw
ip -n guest addr add 10.20.0.15/24 dev g0; ip -n gw addr add 10.20.0.1/24 dev wifi0; ip -n guest link set g0 up; ip -n gw link set wifi0 up
ip -n guest route add default via 10.20.0.1
mkdir -p /etc/netns/guest; echo "nameserver 10.20.0.1" > /etc/netns/guest/resolv.conf
ip netns exec gw dnsmasq -k -p 53 --no-resolv --no-hosts --address=/bank.example/203.0.113.80 --address=/plain.example/203.0.113.81 --address=/login.hotel.example/10.20.0.1 --listen-address=10.20.0.1 --bind-interfaces >/dev/null 2>&1 &
ip netns exec gw nft -f - <<N
table ip portal { chain pre { type nat hook prerouting priority -100;
 iifname "wifi0" ip daddr != 10.20.0.1 tcp dport 80 redirect to :80
 iifname "wifi0" ip daddr != 10.20.0.1 tcp dport 443 redirect to :443
 }
}
N
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -keyout k.pem -out c.pem -days 1 -subj /CN=login.hotel.example 2>/dev/null
cat > portal.py <<P
import http.server, ssl, threading
class H(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def do_GET(s):
        s.send_response(302); s.send_header("Location", "http://login.hotel.example/"); s.send_header("Content-Length", "0"); s.end_headers()
    def log_message(s, *a): pass
a = http.server.ThreadingHTTPServer(("", 80), H); b = http.server.ThreadingHTTPServer(("", 443), H)
c = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER); c.load_cert_chain("c.pem", "k.pem"); b.socket = c.wrap_socket(b.socket, server_side=True)
threading.Thread(target=a.serve_forever).start(); b.serve_forever()
P
ip netns exec gw python3 portal.py >/dev/null 2>&1 & sleep 1.5
echo '$ curl -sS https://bank.example'; ip netns exec guest curl --noproxy '*' -sS https://bank.example 2>&1 | head -1 || true
echo '$ curl -si http://plain.example'; ip netns exec guest curl --noproxy '*' -si http://plain.example
