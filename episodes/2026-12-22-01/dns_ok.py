# Tiny DNS server for the lab: shop.example -> 203.0.113.10
import time
from dnslib import RR, A, QTYPE
from dnslib.server import DNSServer, BaseResolver, DNSLogger
class R(BaseResolver):
    def resolve(self, req, h):
        rep = req.reply()
        if str(req.q.qname).rstrip(".") == "shop.example": rep.add_answer(RR(req.q.qname, QTYPE.A, rdata=A("203.0.113.10"), ttl=300))
        return rep
DNSServer(R(), port=53, address="203.0.113.53", logger=DNSLogger(log="-request,-reply,-truncated,-error,-recv,-send,-data", prefix=False)).start_thread()
while True: time.sleep(60)
