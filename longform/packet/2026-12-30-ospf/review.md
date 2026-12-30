# Review — 2026-12-30-ospf (every-2-days long-form run, engine v2)
- Lab: labs/ospf.sh — 3 FRRouting 8.4 routers (zebra + ospfd per namespace, pathspace -N), two office PCs, main link through a switch namespace (bridge), backup path via r3 with cost 100 per hop. Every terminal card is read verbatim from out/ by make_script.py; filters (cut / grep) are part of the command shown.
- Real failures shown: no route before OSPF (Destination Net Unreachable); "quiet" failure (bridge down, router ports stay UP) → 120 pings / 56 received, longest gap 33.3 s with hello 10 / dead 40; after hello 1 / dead 3 on both ends → 60 pings / 54 received, gap 3.6 s.
- Lab fixes: vtysh.conf warning per namespace; neighbor table cut to 81 columns and route/interface output grepped so terminals stay ≥ 25 px; lsdb blank lines filtered; config shown via `cat` inside the lab.
- prev: 6 captions > 150 px → those segments split at sentence boundaries; neighbor table wrapped at 80 → wrap width 84; decimal comma in bars → sep '.'. Final: OVERFLOW none, VARIETY 100 %.
- Watch 1 (final render, one frame every 10 s, 5–415 s, 3 contact sheets): all cards readable, packets move on topo/seq cards, no frozen frames; one dim frame at 4:55 was the topo fade-in (checked 4:55–5:00, fine). No change needed.
- Transcript 0:40–1:40, 3:35–4:35, 5:30–6:30 matches the script (only "OSP" / "HALO" spelling for OSPF / hello).
- Duration 6:56; video.mp4 91 MB (< 95 MB, no small copy needed).
