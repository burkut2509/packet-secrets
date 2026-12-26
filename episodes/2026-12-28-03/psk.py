"""WPA2-Personal key from Wi-Fi name + password (IEEE 802.11i: PBKDF2-HMAC-SHA1, salt = SSID, 4096 rounds, 32 bytes)."""
import sys, hashlib
ssid, password = sys.argv[1], sys.argv[2]
print("key:", hashlib.pbkdf2_hmac("sha1", password.encode(), ssid.encode(), 4096, 32).hex()[:16] + "...")
