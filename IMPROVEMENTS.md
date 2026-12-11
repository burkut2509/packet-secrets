# Studio improvements backlog (night studio task picks the top open item)

Rules: one item per run; only original drawings/sounds or MIT/Apache/CC0 code; never change voices, licences or
POSTING rules; after a change, render every channel's test episode with --preview, LOOK at the frames, and push only
if nothing regressed. Mark the item done with the date and a one-line note.

Channel priority (Kutay, 2026-12-09): Packet Secrets and nba1o1 are the core channels (Kutay will also film his own
content for them), so when two items are equally important, pick the Packet/nba one first. Just One Tiny Fix may be
replaced next week (chess, or an English NBA channel) — but its daily quality must NOT drop meanwhile; only avoid big
long-term investments that are specific to it.

## Open
- [ ] PRIORITY packet + nba: visuals use too little of the frame (small diagrams, tiny 2nd-line text, lots of empty space). Scale diagrams/cards up ~1.3-1.5x, minimum on-screen text size ~42 px at 1080 wide. Still true on 2026-12-11 renders: chain-node notes (monospace grey), compare-card bodies, nba stat-row labels ("ribaund: Moses Malone") are ~20-24 px; the lower-middle third (between visual and caption) is empty
- [ ] PRIORITY office: meeting-table set is crowded — 3-4 characters overlap (raised arms cross neighbours' heads, chairs merge) in 12-11-02 and 12-11-03; widen seat spacing or scale characters down there. Laptop screen text must fit (12-11-02 "LAPTOP IN TRANSIT" is cut to "IN TRANSI"): auto-shrink laptop text to the screen width
- [ ] all: end card is identical on every Short (packet envelope + SUBSCRIBE, nba ball + ABONE OL) — QUALITY.md requires the end card/CTA to vary. Add 2-3 end-card layouts per channel (e.g. "next secret" teaser card, mascot pose variants, quiz-answer card) and pick one at random per Short, never the same twice in a row
- [ ] office: bottom ~35% is empty floor — frame tighter (camera zoom on characters/desk) so faces and screen text are bigger on a phone (still the case on 2026-12-11)
- [ ] packet: a terminal/lab or field-case moment in most Shorts, not just some
- [ ] packet: new scene type "packet journey" (packet moves hop-by-hop across a map of routers with labels)
- [ ] nba: new scene type "timeline" (years on a line with count-up) for record/history topics (12-11-02 LeBron 1984→2023→2024 would have used it)
- [ ] all: progress bar at top of the video (retention cue)
- [ ] all: smoother scene transitions (slide/zoom) instead of hard cuts, kept inside each scene file
- [ ] office: 2 new sets (kitchen/coffee machine, elevator) + new poses (running, celebrating, hiding under desk) — small, reusable only. Needed: 2 of tomorrow's 3 Shorts use the same meeting-table set with the same boss/Dev/ops line-up

Parked (lower value now): packet animated background grid; nba Topik mascot reactions; per-channel music beds; Dev shirt colours/mug/headphones.

## Done
- [x] 2026-12-11 (night studio) scene-start empty frames: new `enter()` helper (entry 0.25 s from 70 %) in pipeline/render.py and
  nba/render.py. compare: first card on screen at t=0 (nba `delays[0]` ignored), 2nd card keeps its reveal with a 0.25 s entry;
  list: item 1 at t=0; terminal: first (command) line at t=0; nba stat: first row at t=0 (count-up kept); nba player: 0.25 s
  entry. Checked old-vs-new frames at 0.05/0.15/0.4 s for packet 12-12-03 + 12-11-02 and nba 12-11-03 + 12-11-02 (all now show
  the main visual at 0.05 s); test-episode previews (packet, office, nba) unchanged. Office renderer draws everything at once
  (not affected). Takes effect from the next renders; already-scheduled videos were not re-rendered.
- [x] 2026-12-10 (verified by daily review) packet first frame: 12-10-01 re-render and all three 12-11 Shorts show the main visual at 0.3 s. Remaining in-scene empty frames → new PRIORITY item.
- [x] 2026-12-10 (verified by daily review) nba openings: 12-11 openings are court / player jersey / compare cards — all different.
- [x] 2026-12-10 (verified by daily review) office caption word spacing: 12-11 captions no longer touch.
- [x] 2026-12-10 packet: re-render episodes/2026-12-10-01, -02, -03 with the current renderer. They were rendered before the SUBSCRIBE end-card fix: end card shows "FOLLOW" and the voice says "Follow…". The cta `say` lines are already changed to "Subscribe…" in the specs (daily review 2026-12-09). Same file paths (Buffer posts point at the raw URLs), check duration ±1 s, LOOK at the end card, push. Do not touch the Buffer posts. — DONE by night studio 04:55: all three re-rendered with the current renderer (37.6/39.6/40.2 s, within ±0.3 s), end-card frames show SUBSCRIBE, whisper hears "Subscribe…", raw URLs 200 and byte-identical. Note: 2026-12-10-01 frame 0 still shows only the caption (see first-frame item).
- [x] 2026-12-09 nba: sample sheet for Kutay — `team_badge()` + `player_back()` in nba/render.py (not used by any scene yet), `python3 nba/sample_sheet.py` → nba/samples/badges_players.png. Approved by Kutay 2026-12-09 (skin tone per real player added; team colours now allowed in nba/SPEC.md).
- [x] 2026-12-09 all: Shorts safe zone — picture lifted 130 px, captions at y=1360 (~71%), max width 900 (packet + nba). Office captions are at the top already.
