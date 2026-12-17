#!/usr/bin/env bash
# Real lab: phone -> Wi-Fi router -> web server (3 network namespaces). The router records the Wi-Fi side while the phone
# opens one HTTPS page; then we search the recording for the site name and for the page name.
set -e; D=$(mktemp -d); cd $D
trap 'for n in phone rtr web; do ip netns pids $n 2>/dev/null | xargs -r kill 2>/dev/null; ip netns del $n 2>/dev/null; done; rm -rf /etc/netns/phone' EXIT
for n in phone rtr web; do ip netns add $n; ip -n $n link set lo up; done
ip link add p0 netns phone type veth peer name wifi0 netns rtr; ip link add w0 netns web type veth peer name wan0 netns rtr
ip -n phone addr add 192.168.1.20/24 dev p0; ip -n rtr addr add 192.168.1.1/24 dev wifi0
ip -n web addr add 203.0.113.80/24 dev w0; ip -n rtr addr add 203.0.113.1/24 dev wan0
for x in "phone p0" "rtr wifi0" "web w0" "rtr wan0"; do set -- $x; ip -n $1 link set $2 up; done
ip -n phone route add default via 192.168.1.1; ip -n web route add default via 203.0.113.1
ip netns exec rtr sysctl -qw net.ipv4.ip_forward=1
mkdir -p /etc/netns/phone; echo "nameserver 192.168.1.1" > /etc/netns/phone/resolv.conf
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -keyout k.pem -out c.pem -days 1 -subj /CN=shop.example -addext subjectAltName=DNS:shop.example 2>/dev/null
mkdir www; echo "<h1>gold ring</h1>" > www/ring-for-anna
(cd www && ip netns exec web openssl s_server -accept 443 -key ../k.pem -cert ../c.pem -WWW -quiet >/dev/null 2>&1 &)
ip netns exec rtr dnsmasq -k -p 53 --no-resolv --no-hosts --address=/shop.example/203.0.113.80 --listen-address=192.168.1.1 --bind-interfaces >/dev/null 2>&1 &
sleep 1
ip netns exec rtr tcpdump -i wifi0 -U -w visit.pcap >/dev/null 2>&1 & sleep 1
echo "# phone"; echo '$ curl https://shop.example/ring-for-anna'
ip netns exec phone curl --noproxy '*' -sS --cacert c.pem https://shop.example/ring-for-anna
sleep 1; ip netns exec rtr pkill tcpdump 2>/dev/null || true; sleep .5
echo "# router: recorded the Wi-Fi side in visit.pcap"
echo '$ grep -ac shop.example visit.pcap'; grep -ac shop.example visit.pcap || true
echo '$ grep -ac ring-for-anna visit.pcap'; grep -ac ring-for-anna visit.pcap || true
echo '$ grep -ac "gold ring" visit.pcap'; grep -ac "gold ring" visit.pcap || true
echo '$ tcpdump -nr visit.pcap port 53'; tcpdump -tnr visit.pcap port 53 2>/dev/null
