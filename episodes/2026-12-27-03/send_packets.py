from scapy.all import sendp, Ether, IP, UDP, conf
conf.verb = 0
sendp(Ether() / IP(dst="192.168.1.1") / UDP(dport=53), iface="wan0", count=100)
