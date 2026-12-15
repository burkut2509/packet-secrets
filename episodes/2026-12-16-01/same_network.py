from ipaddress import ip_address as ip, ip_network
lan = ip_network("192.168.1.0/24")
print(">>> lan = ip_network('192.168.1.0/24')")
print(">>> ip('192.168.1.42') in lan"); print(ip("192.168.1.42") in lan)
print(">>> ip('8.8.8.8') in lan"); print(ip("8.8.8.8") in lan)
