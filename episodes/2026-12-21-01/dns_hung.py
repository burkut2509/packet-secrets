import socket
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.bind(("192.168.1.1", 53))
while True: s.recvfrom(512)   # takes the question, never answers (a hung DNS forwarder)
