server|iptables -I INPUT -p icmp --icmp-type fragmentation-needed -j ACCEPT
