"""Lab for 2026-12-28-02: a lab CA plus three server certs for shop.lab
(expired / issued for another name / valid). Writes PEM files to the given folder."""
import sys, datetime as dt
from pathlib import Path
from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
now = dt.datetime.now(dt.timezone.utc)
def key(): return ec.generate_private_key(ec.SECP256R1())
def save(name, k, c):
    (out/f"{name}.key").write_bytes(k.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()))
    (out/f"{name}.pem").write_bytes(c.public_bytes(serialization.Encoding.PEM))
cak = key(); can = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "Packet Secrets Lab CA")])
ca = (x509.CertificateBuilder().subject_name(can).issuer_name(can).public_key(cak.public_key())
      .serial_number(x509.random_serial_number()).not_valid_before(now - dt.timedelta(days=800))
      .not_valid_after(now + dt.timedelta(days=800))
      .add_extension(x509.BasicConstraints(ca=True, path_length=None), critical=True).sign(cak, hashes.SHA256()))
save("ca", cak, ca)
def leaf(name, host, nb, na):
    k = key(); c = (x509.CertificateBuilder().subject_name(x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, host)]))
        .issuer_name(can).public_key(k.public_key()).serial_number(x509.random_serial_number())
        .not_valid_before(nb).not_valid_after(na)
        .add_extension(x509.SubjectAlternativeName([x509.DNSName(host)]), critical=False).sign(cak, hashes.SHA256()))
    save(name, k, c)
leaf("expired", "shop.lab", now - dt.timedelta(days=400), now - dt.timedelta(days=10))
leaf("wrongname", "other.lab", now - dt.timedelta(days=10), now + dt.timedelta(days=80))
leaf("valid", "shop.lab", now - dt.timedelta(days=10), now + dt.timedelta(days=80))
print("ok")
