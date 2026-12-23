# Lab DNS server on 127.0.0.1:53: knows router.lab only; every other name gets NXDOMAIN, like a resolver for an unregistered domain.
import time
from dnslib import RR, A, QTYPE, RCODE
from dnslib.server import DNSServer, BaseResolver, DNSLogger
class R(BaseResolver):
    def resolve(self, req, h):
        rep = req.reply(); q = str(req.q.qname).rstrip(".")
        if q == "router.lab":
            if req.q.qtype == QTYPE.A: rep.add_answer(RR(q + ".", QTYPE.A, rdata=A("192.168.1.1"), ttl=300))
        else: rep.header.rcode = RCODE.NXDOMAIN
        return rep
s = DNSServer(R(), port=53, address="127.0.0.1", logger=DNSLogger(log="-request,-reply,-truncated,-error,-recv,-send,-data", prefix=False))
s.start_thread(); time.sleep(20)
