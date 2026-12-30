# Review — 2026-12-30-x-port-forwarding (extra reserve run, engine v2)
- Lab: labs/port_forwarding.sh in network namespaces (router with NAT + FORWARD DROP, LAN bridge, internet router, phone, scanner); every terminal card is read verbatim from out/ by make_script.py (long lines only wrapped).
- Lab fix: with br_netfilter loaded, LAN-to-LAN traffic on the router bridge also hits FORWARD → the laptop could not reach the Pi; added `-A FORWARD -i br0 -o br0 -j ACCEPT` (explained in the script comment).
- Failures shown are real: private address unreachable, RST from the router on :80, DNAT alone timing out (FORWARD policy DROP counted 4 packets), no hairpin from inside, scanner reaching both forwards; fix with ctstate DNAT + source restriction.
- prev: captions over 150 px on 7 cards → long segments split at sentence boundaries; truncated topology subtitles and a cluttered drop label shortened. Final: OVERFLOW none, VARIETY 100 %.
- Watch 1 (final render, frame every 10 s, 5–475 s): scanner card font too small (where panel) and DNAT counters wrapped badly → scanner card full width, counters captured as `iptables -v -S` (lab re-run, spoken facts unchanged), re-rendered.
- Watch 2: checked 5:28, 6:43, 6:56 — readable, highlights on the right tokens.
- Transcript 1:35–2:35, 4:10–5:10, 6:40–7:40 matches the script (only "flags R" → "flags are", Pi → "pie").
- 8:00; video.mp4 96 MB → small.mp4 (79 MB) made per the hand-over rule.
