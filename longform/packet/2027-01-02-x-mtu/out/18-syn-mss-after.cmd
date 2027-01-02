server|tcpdump -n -i eth0 -c 1 'tcp[tcpflags] & tcp-syn != 0 and dst port 80'
