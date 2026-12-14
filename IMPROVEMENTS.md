# Studio improvements backlog (night studio task picks the top open item)

Rules: one item per run; only original drawings/sounds or MIT/Apache/CC0 code; never change voices, licences or
POSTING rules; after a change, render every channel's test episode with --preview, LOOK at the frames, and push only
if nothing regressed. Mark the item done with the date and a one-line note.

Channel priority (Kutay, 2026-12-09): Packet Secrets and nba1o1 are the core channels (Kutay will also film his own
content for them), so when two items are equally important, pick the Packet/nba one first. Just One Tiny Fix may be
replaced next week (chess, or an English NBA channel) — but its daily quality must NOT drop meanwhile; only avoid big
long-term investments that are specific to it.

## Open
- [ ] PRIORITY all: end card is identical on every Short — all 9 Shorts of 2026-12-12 end on the same frame (packet envelope + SUBSCRIBE + @packetsecrets, nba ball + ABONE OL + @nba1o1tr). QUALITY.md requires the end card/CTA to vary (inauthentic/repetitive-content risk). Add 2-3 end-card layouts per channel (e.g. "next secret" teaser card with tomorrow's topic, mascot pose variants, quiz-answer card) and pick one per Short, never the same twice in a row. Unchanged on all 18 Shorts of 12-12 + 12-13 (packet envelope/SUBSCRIBE, nba ball/ABONE OL) — this is now the most repeated frame on both core channels. Still identical on all six 12-14 packet/nba Shorts (only the caption under it changes). 12-15 check: still identical on all six 12-15 packet/nba Shorts (27 core-channel Shorts in a row with the same last frame).
- [ ] PRIORITY packet: new scene type "packet journey" (packet moves hop-by-hop across a map of routers with labels) — would give NAT/firewall/traceroute topics a different look from the flow/chain diagrams used in every Short. Why now (daily review 12-14): Packet is the weakest channel (12-11..12-13 posts 137-336 views vs nba ~1,000-1,200 and JOTF ~1,000) and all 9 Shorts of 12-13..12-15 are built from the same 5 scene types (compare/flow/terminal/list/title); 12-15-01's NAT scene is a small router-cloud line floating in an empty frame
- [ ] PRIORITY office: framing. (a) Bottom ~40% is empty floor in every 12-11/12-12 frame — zoom the camera on characters/desk so faces and screen text are ~1.4x bigger on a phone. (b) Props get covered/cut: in 12-12-03 ops stands in front of the laptop ("UPDATING 99%" half hidden); 12-11-02 laptop text was cut to "IN TRANSI" — auto-shrink laptop text to the screen width and never place a standing character over the desk prop. (c) Meeting table: max 3 characters, no arm/head overlapping a neighbour (12-11-02/03 overlapped; 12-12 with 2 people was fine). 12-13 check: (a) still true — bottom ~35% is brick floor in every frame of all three; (c) fine now (3 at the table, no overlap). Also add a renderer/spec check: the wall clock must never go backwards between beats (12-13-03 shows 10:01 → 10:00 → 10:01) 12-14 check: (a) still true (bottom ~35% brick floor in all three); (b) again in 12-14-03 — ops stands in front of Dev's desk and covers half the laptop for the whole first beat; clock never went backwards (fixed by the runbook rule). 12-15 check: (a) still true in all three; (b) again in 12-15-01 — ops stands in front of Dev's desk for the last 3 beats (~10 s) and covers Dev's arm/laptop edge; new (d): 12-15-02 (talk set, boss + Dev) is almost one frozen frame for 22 s — add small idle motion (blink, head bob, gesture on each spoken line) so a 2-person talk beat is never static.
- [ ] nba: new scene type "timeline" (years on a line with count-up) for record/history topics (12-12-02 "1967 → bugün" and 12-12-03 Hedo 2000→2008→2009→2016 would both have used it; 12-15-01 Jordan 1991-93 / 1996-98 was shown as two stacked lists of the same 'Final MVP' rows instead)
- [ ] packet: terminal frame size/position is fixed — the "IN MY LAB" terminal is the same small top-half box at the same place in every Short (all three 12-14 Shorts, scene 3-4). Add a full-height terminal variant (big font, few lines, fills y=200-1250) and a split variant (terminal top, diagram bottom) the spec can choose
- [ ] all: progress bar at top of the video (retention cue)
- [ ] all: smoother scene transitions (slide/zoom) instead of hard cuts, kept inside each scene file
- [ ] office: 2 new sets (kitchen/coffee machine, elevator) + new poses (running, celebrating, hiding under desk) — small, reusable only. Today only desk / standing-talk / meeting exist; 12-12-01 and 12-12-02 both use desk + standing-talk. 12-15-03's punchline ("I'm 43rd in line" for the new coffee machine) is only spoken — a kitchen set with a queue would have shown the joke

Parked (lower value now): packet animated background grid; nba Topik mascot reactions; per-channel music beds; Dev shirt colours/mug/headphones.

## Done
- [x] 2026-12-14 (night studio) PRIORITY packet + nba frame fill: shared layout band (pre-lift y=450-1420, i.e. final
  320-1290 right above the caption) + `wrap_text()` (word-wrap, never below 42 px body text) in pipeline/render.py and
  nba/render.py. compare: two 500x910 cards fill the band, heads 88 px (2-line wrap), lines 62→42 px wrapped and centred,
  icons 0.95x, nba big number 280 px placed under a 2-line head; list: rows spread over the band, 78 px text, 2-line wrap;
  terminal: biggest mono size 72→46 px without wrapping, else wrapped ≥ 42 px; box hugs its output, centred in the band;
  long output scrolls (never shrinks), wraps at _ - , : / . instead of mid-token; new spec field `focus: true` keeps only
  the command + highlighted lines (still real output); chain: nodes spread over the band, labels 64 px, notes 46 px;
  flow: nodes 1.25x, labels ≥ 50 px, packets 52 px, result badge 80 px; nba stat: rows up to 250 px tall, values up to
  110 px, labels 60 px (2-line wrap). Checked old-vs-new frames of all six 12-14 + 12-15 packet and nba Shorts and the
  three test-episode previews (packet, office untouched, nba): no overlap, nothing cut off. Takes effect from the next
  renders; already-scheduled videos were not re-rendered. Title/big, court, player and cta scenes unchanged.
- [x] 2026-12-13 (daily review) office audio check: all three 12-14 office review.md now include a faster-whisper transcript check (12-14-02 caught "Per" heard as "For"). A shared pipeline/check_audio.py would still be nice but is no longer needed for the check to run.
- [x] 2026-12-12 (daily review) packet skeleton variety: the 12-13 Shorts end on quiz / on-the-job compare / engineer-tip card — only one tip card, as the runbook rule asks. Rule kept in RUNBOOK.md.
- [x] 2026-12-12 (daily review) packet audio check: the 12-13 packet run transcribed all three Shorts with faster-whisper (and fixed "DDoS" pronunciation from it). Office part stays open.
- [x] 2026-12-11 (daily review) packet: terminal/lab moment in most Shorts — all three 12-12 Shorts have a real-output terminal scene (python sockets, iptables DROP, iptables MASQUERADE). Item closed; keep it as a runbook rule.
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
