import sys
from scapy.layers.dot11 import Dot11EltRSN, RSNCipherSuite, AKMSuite
c = {"tkip": 2, "aes": 4}[sys.argv[1]]
raw = bytes(Dot11EltRSN(group_cipher_suite=RSNCipherSuite(cipher=c),
      pairwise_cipher_suites=[RSNCipherSuite(cipher=c)], akm_suites=[AKMSuite(suite=2)]))
e = Dot11EltRSN(raw)  # parse it back, as a phone would
print("cipher:", e.pairwise_cipher_suites[0].sprintf("%cipher%"))
print("auth:  ", e.akm_suites[0].sprintf("%suite%"))
