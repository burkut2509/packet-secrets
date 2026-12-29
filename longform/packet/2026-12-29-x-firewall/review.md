# Review — 2026-12-29-x-firewall (extra reserve run)
- Lab: labs/home_firewall.sh run in network namespaces; every terminal card is read verbatim from out/ by make_script.py (long lines wrapped only).
- Topic switch: VLANs was claimed first, but this cloud kernel has no CONFIG_VLAN_8021Q (vlan devices and bridge vlan_filtering fail), so VLANs was released back to "next" and firewall claimed.
- Round 1 (asm 7.13 min, below 8): added 1.0 s hold on every terminal card, speed 0.93, two content segments (UDP tracking, ufw/firewalld) → 8.23 min, 1,258 words. Final-counters card overflowed → per-card font size (fs) in page.html + matching wrap width.
- Watch (final render): 14 frames at 0:01, 0:15, 0:40, 1:15, 1:50, 2:30, 3:20, 4:05, 4:50, 5:30, 6:20, 7:00, 7:50, 8:12 — no cut-off text, highlights on the right tokens, CTA says subscribe.
- Thumbnail: first version's "IN" ran into the diagonal → retitled "FIREWALL: WHY REPLIES GET IN".
- Audio: faster-whisper on 1:35–2:35, 4:05–5:05, 6:35–7:35 matches the script (only spelling: conntrack→"contract", ufw→"UFWA").
