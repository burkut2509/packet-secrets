#!/usr/bin/env python3
# Real lab: print what a subnet mask means for one home network, using Python's ipaddress module.
import ipaddress, sys
n = ipaddress.ip_network(sys.argv[1])
h = list(n.hosts())
print(f"mask   {n.netmask}"); print(f"prefix /{n.prefixlen}")
print(f"first  {h[0]}"); print(f"last   {h[-1]}"); print(f"usable {len(h)}")
