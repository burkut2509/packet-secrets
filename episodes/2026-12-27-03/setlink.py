import sys
from pyroute2 import IPRoute
ip = IPRoute()
if sys.argv[1] == "create":
    ip.link("add", ifname="wan0", kind="veth", peer="modem0")
    ip.link("set", index=ip.link_lookup(ifname="wan0")[0], state="up")
else:  # plug in the other end
    ip.link("set", index=ip.link_lookup(ifname="modem0")[0], state="up")
