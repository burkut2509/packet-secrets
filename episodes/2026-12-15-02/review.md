# Review 2026-12-15-02 (Quantum Computer vs Encryption: Myth vs Fact, 63.3 s)
- Format: Myth vs Fact; lab position = MIDDLE (scene 3). vidIQ (1 call): "quantum computer" ~463k/mo, "post quantum cryptography" ~108k -> title keyword "Quantum Computer".
- Lab: real local TLS 1.3 handshake (pipeline/lab.py tls, OpenSSL 3.0): TLS_AES_256_GCM_SHA384, ECDSA, X25519.
- Facts: Shor breaks RSA/ECC (key exchange + signatures); Grover halves symmetric key strength (AES-256 -> ~128-bit); NIST FIPS 203 ML-KEM (Aug 2024); Chrome/Firefox use hybrid X25519MLKEM768 by default.
- Preview: 71.8 s -> tightened wording without dropping facts -> 62 s.
- Watch 1: "ECDSA" heard as "XSA", "halves" as "has" -> "E C D S A", "cuts its strength in half", "M L KEM".
- Watch 2: transcript clean. Watch 3: hook + end card OK, no "follow". Done.
