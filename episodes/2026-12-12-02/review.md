# Review 2026-12-12-02 (Firewall Explained: How It Decides Allow or Drop, 57.2 s)
- Format: "What happens when" (packet hits a firewall).
- Lab: real iptables in this session: nc to a local web server on 8080 succeeded; after `iptables -A INPUT -p tcp --dport 8080 -j DROP` the same check timed out; counter 3 packets (SYN + 2 retransmits). Rule removed afterwards.
- Watch 1 (frames): hook at 0.3 s shows Internet -> Firewall with the "to port 22" packet; terminal lines wrap but stay inside the window; end card SUBSCRIBE. Nothing to fix.
- Audio: faster-whisper not installed -> skipped.
