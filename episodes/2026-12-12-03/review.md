# Review 2026-12-12-03 (How NAT Lets Your Whole House Share One IP, 53.8 s)
- Format: "Explained" step by step (outbound -> NAT table -> reply), different angle from 12-09-01 (public vs private IP).
- Lab: real `iptables -t nat ... -o wan0 -j MASQUERADE` + listing, on a test interface name (wan0) so it touched no live traffic; removed afterwards. 203.0.113.7 is a documentation address.
- Watch 1 (frames): hook at 0.3 s shows the device -> router -> internet chain; NAT table text fits; engineer-tip compare cards fade in ~0.5 s (known renderer item in IMPROVEMENTS.md); end card SUBSCRIBE. Nothing to fix.
- Audio: faster-whisper not installed -> skipped.
