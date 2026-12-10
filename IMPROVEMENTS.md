# Studio improvements backlog (night studio task picks the top open item)

Rules: one item per run; only original drawings/sounds or MIT/Apache/CC0 code; never change voices, licences or
POSTING rules; after a change, render every channel's test episode with --preview, LOOK at the frames, and push only
if nothing regressed. Mark the item done with the date and a one-line note.

Channel priority (Kutay, 2026-12-09): Packet Secrets and nba1o1 are the core channels (Kutay will also film his own
content for them), so when two items are equally important, pick the Packet/nba one first. Just One Tiny Fix may be
replaced next week (chess, or an English NBA channel) — but its daily quality must NOT drop meanwhile; only avoid big
long-term investments that are specific to it.

## Open
- [ ] PRIORITY packet + nba: visuals use too little of the frame (small diagrams, tiny 2nd-line text, lots of empty space). Scale diagrams/cards up ~1.3-1.5x, minimum on-screen text size ~42 px at 1080 wide. Still true on 2026-12-10 renders: chain-node notes (monospace grey) and compare-card lines are ~24 px; nba stat/title scenes leave the middle third empty
- [ ] PRIORITY packet: first frame must already show the visual. 2026-12-10-01 shows only a caption on an empty grid for ~1.2 s (card fades in late). Make the first scene's main visual fully visible from frame 0 (no intro fade on scene 1) in all three renderers
- [ ] office: bottom ~35% is empty floor — frame tighter (camera zoom on characters/desk) so faces and screen text are bigger on a phone (still the case on 2026-12-10)
- [ ] office: caption word spacing too tight — words touch ("EVENHECAN'TREADIT", "2:47PM", "TAKETWOWINS"); add ~0.3 em gap between word chips
- [ ] nba: all three 2026-12-10 Shorts open with the same big-number `title` layout + orange sub line; add 1–2 alternative opening layouts (e.g. court-first, player-first) so a day's openings differ visually
- [ ] packet: a terminal/lab or field-case moment in most Shorts, not just some
- [ ] packet: new scene type "packet journey" (packet moves hop-by-hop across a map of routers with labels)
- [ ] nba: new scene type "timeline" (years on a line with count-up) for record/history topics
- [ ] all: progress bar at top of the video (retention cue)
- [ ] all: smoother scene transitions (slide/zoom) instead of hard cuts, kept inside each scene file
- [ ] office: 2 new sets (kitchen/coffee machine, elevator) + new poses (running, celebrating, hiding under desk) — small, reusable only

Parked (lower value now): packet animated background grid; nba Topik mascot reactions; per-channel music beds; Dev shirt colours/mug/headphones.

## Done
- [x] 2026-12-10 packet: re-render episodes/2026-12-10-01, -02, -03 with the current renderer. They were rendered before the SUBSCRIBE end-card fix: end card shows "FOLLOW" and the voice says "Follow…". The cta `say` lines are already changed to "Subscribe…" in the specs (daily review 2026-12-09). Same file paths (Buffer posts point at the raw URLs), check duration ±1 s, LOOK at the end card, push. Do not touch the Buffer posts. — DONE by night studio 04:55: all three re-rendered with the current renderer (37.6/39.6/40.2 s, within ±0.3 s), end-card frames show SUBSCRIBE, whisper hears "Subscribe…", raw URLs 200 and byte-identical. Note: 2026-12-10-01 frame 0 still shows only the caption (see first-frame item).
- [x] 2026-12-09 nba: sample sheet for Kutay — `team_badge()` + `player_back()` in nba/render.py (not used by any scene yet), `python3 nba/sample_sheet.py` → nba/samples/badges_players.png. Approved by Kutay 2026-12-09 (skin tone per real player added; team colours now allowed in nba/SPEC.md).
- [x] 2026-12-09 all: Shorts safe zone — picture lifted 130 px, captions at y=1360 (~71%), max width 900 (packet + nba). Office captions are at the top already.
