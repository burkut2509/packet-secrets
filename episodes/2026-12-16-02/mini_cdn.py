# Tiny lab CDN: an origin server and an edge cache on 127.0.0.1.
# The edge serves from its cache when it can (HIT) and only asks the origin on a MISS.
import http.server, threading, urllib.request, time, subprocess, sys
class Origin(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        body = b"video-segment-001" * 1000
        self.send_response(200); self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
    def log_message(self, *a): pass
cache = {}
class Edge(http.server.BaseHTTPRequestHandler):
    def do_HEAD(self): self.serve(head=True)
    def do_GET(self): self.serve()
    def serve(self, head=False):
        if self.path in cache:
            body, t0 = cache[self.path]; status = "HIT"
        else:
            body = urllib.request.urlopen("http://127.0.0.1:8080" + self.path).read(); t0 = time.time()
            cache[self.path] = (body, t0); status = "MISS"
        self.send_response(200); self.send_header("X-Cache", status)
        self.send_header("Age", str(int(time.time() - t0))); self.send_header("Content-Length", str(len(body))); self.end_headers()
        if not head: self.wfile.write(body)
    def log_message(self, *a): pass
for port, h in ((8080, Origin), (8081, Edge)):
    threading.Thread(target=http.server.HTTPServer(("127.0.0.1", port), h).serve_forever, daemon=True).start()
time.sleep(0.3)
for i in range(2):
    if i: time.sleep(2)
    print("$ curl -sI http://127.0.0.1:8081/seg1.ts")
    out = subprocess.run(["curl", "-sI", "http://127.0.0.1:8081/seg1.ts"], capture_output=True, text=True).stdout
    for line in out.splitlines():
        if line.split(":")[0] in ("X-Cache", "Age"): print(line)
