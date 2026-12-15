# Build a real SNMPv2c GET with scapy, send it over UDP to a listener on 127.0.0.1,
# and print exactly what anyone on the path receives.
import socket, threading
from scapy.all import SNMP, SNMPget, SNMPvarbind, ASN1_OID, raw
rx = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); rx.bind(("127.0.0.1", 1161))
pkt = SNMP(version=1, community="MyS3cret", PDU=SNMPget(varbindlist=[SNMPvarbind(oid=ASN1_OID("1.3.6.1.2.1.1.5.0"))]))
tx = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); tx.sendto(raw(pkt), ("127.0.0.1", 1161))
data, _ = rx.recvfrom(2048)
print("$ python3 snmp_sniff.py")
print("bytes on the wire:", data[:16].hex(" "), "...")
print("readable text:", "".join(chr(b) if 32 <= b < 127 else "." for b in data))
print("community =", SNMP(data).community.val.decode())
