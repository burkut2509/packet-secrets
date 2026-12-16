"""RFC 6238 TOTP in a few lines (SHA-1, 6 digits, 30 s). Checked against the RFC's own test vector."""
import hmac, struct
def totp(secret, now):
    h = hmac.new(secret, struct.pack(">Q", now // 30), "sha1").digest()
    o = h[-1] & 15
    return f"{(int.from_bytes(h[o:o+4], 'big') & 0x7fffffff) % 10**6:06d}"
key = b"12345678901234567890"            # RFC 6238 public test secret
assert totp(key, 59) == "287082"         # RFC 6238 appendix B: 94287082
t = 1797500040 // 30 * 30
for dt in (0, 29, 30):
    print(f">>> totp(key, t+{dt})"); print(repr(totp(key, t + dt)))
