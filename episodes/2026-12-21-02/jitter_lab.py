"""Lab simulation (real UDP packets on 127.0.0.1, measured round-trip times).
A gaming PC pings the same server over two paths. Both paths add the same 2 ms base delay.
The "wifi" path also models Wi-Fi: in 3 of 10 frames the air is busy (another device is sending: wait 5-40 ms),
and 1 in 10 frames is lost and resent (+10-30 ms). ping10 prints 10 round-trip times rounded to whole ms."""
import socket, threading, time, random, sys
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else None)
def server(port, wifi):
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.bind(("127.0.0.1", port))
    while True:
        data, addr = s.recvfrom(64)
        d = 0.002
        if wifi:
            if random.random() < 0.3: d += random.uniform(0.005, 0.040)
            if random.random() < 0.1: d += random.uniform(0.010, 0.030)
        threading.Timer(d, s.sendto, (data, addr)).start()
for port, wifi in ((40001, False), (40002, True)):
    threading.Thread(target=server, args=(port, wifi), daemon=True).start()
time.sleep(0.3)
def ping10(name, port):
    c = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); c.settimeout(1); out = []
    for i in range(10):
        t = time.perf_counter(); c.sendto(b"ping%d" % i, ("127.0.0.1", port)); c.recvfrom(64)
        out.append(round((time.perf_counter() - t) * 1000)); time.sleep(0.2)
    print(f"$ ping10 {name}"); print(" ".join(map(str, out)), "ms")
ping10("cable", 40001); ping10("wifi", 40002)
