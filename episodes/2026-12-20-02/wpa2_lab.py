#!/usr/bin/env python3
# Real lab: the WPA2-Personal master key (PMK) is PBKDF2-HMAC-SHA1(password, SSID, 4096 iterations, 32 bytes).
# Anyone who recorded the handshake can test password guesses offline with this same function, no router involved.
import hashlib, sys, time
ssid = "HomeWiFi"
if sys.argv[1] == "key":
    pw = sys.argv[2]
    print("PMK", hashlib.pbkdf2_hmac("sha1", pw.encode(), ssid.encode(), 4096, 32).hex()[:32] + "...")
else:
    n = int(sys.argv[2]); t = time.time()
    for i in range(n):
        hashlib.pbkdf2_hmac("sha1", f"guess{i:06d}".encode(), ssid.encode(), 4096, 32)
    dt = time.time() - t
    print(f"{n} guesses in {dt:.1f} s")
