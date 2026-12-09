"""Tiny local lab: produces REAL tool output for terminal scenes (no internet needed).

Usage: python3 pipeline/lab.py <experiment> [args] > episodes/<id>/lab_<name>.txt
Experiments:
  dns  <name> <ip>        run a local DNS server (dnslib) and query it; prints dig-style answer
  tls                      local openssl s_server + s_client TLS 1.3 handshake summary
  syn                      craft a TCP SYN with scapy and show its header fields
  ip   <addr>              classify an IPv4 address (private/public/loopback...) with Python ipaddress
  subnet <cidr>            network, broadcast, host range and mask for a CIDR
  ping [host] [count]      real ICMP echo request/reply with a raw socket (default 127.0.0.1, 4 pings)
  route                    the lab machine's real routing table (/proc/net/route), ip-route style
Everything runs on 127.0.0.1 inside the session; say "in my lab" in the video, never claim it is a capture
of a real public website.
"""
import subprocess, sys, time, socket, ipaddress, tempfile, os

def dns(name, ip):
    from dnslib import DNSRecord, RR, A, QTYPE
    from dnslib.server import DNSServer, BaseResolver, DNSLogger
    class R(BaseResolver):
        def resolve(self, req, h):
            rep = req.reply(); q = str(req.q.qname)
            if q.rstrip(".") == name.rstrip("."):
                rep.add_answer(RR(q, QTYPE.A, rdata=A(ip), ttl=300))
            return rep
    srv = DNSServer(R(), port=5353, address="127.0.0.1", logger=DNSLogger(log="-request,-reply,-truncated,-error,-recv,-send,-data", prefix=False)); srv.start_thread(); time.sleep(0.3)
    t0 = time.time()
    raw = DNSRecord.question(name).send("127.0.0.1", 5353, timeout=2)
    ms = (time.time() - t0) * 1000
    print(f"$ dig @127.0.0.1 -p 5353 {name}")
    print(DNSRecord.parse(raw))
    print(f";; Query time: {ms:.1f} msec")
    srv.stop()

def tls():
    d = tempfile.mkdtemp()
    key, crt = os.path.join(d, "k.pem"), os.path.join(d, "c.pem")
    subprocess.run(["openssl", "req", "-x509", "-newkey", "ec", "-pkeyopt", "ec_paramgen_curve:prime256v1", "-nodes",
                    "-keyout", key, "-out", crt, "-days", "1", "-subj", "/CN=lab.local"], capture_output=True, check=True)
    s = subprocess.Popen(["openssl", "s_server", "-accept", "8443", "-key", key, "-cert", crt, "-www", "-quiet"],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(0.8)
    out = subprocess.run(["openssl", "s_client", "-connect", "127.0.0.1:8443", "-brief"], input=b"Q\n",
                         capture_output=True, timeout=10)
    s.terminate()
    print("$ openssl s_client -connect 127.0.0.1:8443 -brief")
    for line in (out.stdout + out.stderr).decode().splitlines():
        if line.strip() and not any(x in line for x in ("verify", "Verif", "DONE", "SSL_get_servername", "depth=")):
            print(line)

def syn():
    from scapy.all import IP, TCP
    p = IP(src="192.168.1.20", dst="142.250.180.14") / TCP(sport=51514, dport=443, flags="S", seq=1000)
    print(">>> IP(dst='142.250.180.14')/TCP(dport=443, flags='S')")
    print(p.summary())
    for f in ("src", "dst", "ttl"):
        print(f"  IP.{f:<6}= {getattr(p[IP], f)}")
    for f in ("sport", "dport", "flags", "seq"):
        print(f"  TCP.{f:<5}= {getattr(p[TCP], f)}")
    print(f"  bytes  = {len(bytes(p))}")

def ipinfo(addr):
    a = ipaddress.ip_address(addr)
    print(f">>> ip_address('{addr}')")
    for k in ("is_private", "is_global", "is_loopback", "is_multicast"):
        print(f"  {k:<12} = {getattr(a, k)}")

def subnet(cidr):
    n = ipaddress.ip_network(cidr, strict=False)
    hosts = list(n.hosts())
    print(f">>> ip_network('{cidr}')")
    print(f"  network   = {n.network_address}")
    print(f"  netmask   = {n.netmask}")
    print(f"  broadcast = {n.broadcast_address}")
    if hosts: print(f"  hosts     = {hosts[0]} - {hosts[-1]}")
    print(f"  usable    = {max(0, n.num_addresses - 2)}")

def ping(host="127.0.0.1", count="4"):
    import struct, socket as so
    def cks(b):
        if len(b) % 2: b += b"\0"
        x = sum(struct.unpack("!%dH" % (len(b) // 2), b)); x = (x >> 16) + (x & 0xffff); x += x >> 16
        return ~x & 0xffff
    s = so.socket(so.AF_INET, so.SOCK_RAW, so.IPPROTO_ICMP); s.settimeout(2)
    pid = os.getpid() & 0xffff; rtts = []
    print(f"$ python3 lab.py ping {host}")
    for seq in range(1, int(count) + 1):
        body = b"x" * 56
        pkt = struct.pack("!BBHHH", 8, 0, cks(struct.pack("!BBHHH", 8, 0, 0, pid, seq) + body), pid, seq) + body
        t0 = time.perf_counter(); s.sendto(pkt, (host, 0))
        while True:
            data, addr = s.recvfrom(1024); ih = (data[0] & 0xf) * 4
            typ, _, _, rid, rseq = struct.unpack("!BBHHH", data[ih:ih + 8])
            if typ == 0 and rid == pid and rseq == seq: break
        ms = (time.perf_counter() - t0) * 1000; rtts.append(ms)
        print(f"64 bytes from {addr[0]}: icmp_seq={seq} ttl={data[8]} time={ms:.3f} ms")
        time.sleep(0.2)
    print(f"rtt min/avg/max = {min(rtts):.3f}/{sum(rtts)/len(rtts):.3f}/{max(rtts):.3f} ms")

def route():
    import struct
    q = lambda h: socket.inet_ntoa(struct.pack("<I", int(h, 16)))
    print("$ python3 lab.py route")
    for line in open("/proc/net/route").read().splitlines()[1:]:
        f = line.split()
        dst, gw, mask = q(f[1]), q(f[2]), q(f[7])
        if dst == "0.0.0.0":
            print(f"default via {gw} dev {f[0]}")
        else:
            bits = bin(int(f[7], 16)).count("1")
            print(f"{dst}/{bits} dev {f[0]} scope link")

if __name__ == "__main__":
    cmd, *a = sys.argv[1:]
    {"dns": dns, "tls": tls, "syn": syn, "ip": ipinfo, "subnet": subnet, "ping": ping, "route": route}[cmd](*a)
