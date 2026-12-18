# Studio improvements backlog (night studio task picks the top open item)

Rules: one item per run; only original drawings/sounds or MIT/Apache/CC0 code; never change voices, licences or
POSTING rules; after a change, render every channel's test episode with --preview, LOOK at the frames, and push only
if nothing regressed. Mark the item done with the date and a one-line note.

Channel priority (Kutay, 2026-12-09): Packet Secrets and nba1o1 are the core channels (Kutay will also film his own
content for them), so when two items are equally important, pick the Packet/nba one first. Just One Tiny Fix may be
replaced next week (chess, or an English NBA channel) — but its daily quality must NOT drop meanwhile; only avoid big
long-term investments that are specific to it.

## Open
- [ ] PRIORITY packet + nba caption chunker (`caption_chunks` / `draw_caption`), three faults in one place: (a) never split a negation from its verb: 12-16-01 shows "GENELDE HÜCUM FAULÜ" alone although the sentence says "genelde hücum faulü alamaz", so a muted viewer reads the opposite rule; (b) no one-word leftovers: "CARD." "ONE." "ADDRESS." "İÇİN." "IT." stand alone for a beat (12-16, 12-17): join a last single word to the chunk before it; (c) long Turkish chunks shrink to about half the normal size ("BASKETBOLUN BİLİNMEYEN HİKÂYELERİ" in 12-17-01, "HÜCUMCU ŞUTA YÜKSELDİKTEN" in 12-16-01): split by width so text never goes under ~64 px. nba 12-16-01 was refused by Buffer today and is not public: re-render it after this fix and upload the new file before it is used. Seen again on 12-18/12-19: "ANDROID," "EXPLODES," "PAGE." "QUIET." "ÇALINIR:" "TEMAS." alone, and small text in nba 12-18-02 ("KORKULUĞU O YÜKSEKLİKTEYDİ."). Still in the 12-20 renders: "ROUTER." "JOIN." (packet 12-20-02), "OLDU." (nba 12-19-01).
- [ ] PRIORITY nba: half-empty frames in `stat` and the closing-question scene (nba/render.py). (a) `stat` rows still appear one by one (left out of the 12-18 compare/list fix): the hook of 12-19-03 shows only "1967 ABA'da" in the top third for ~8 s, 12-19-01 "SAYI KRALI + MVP" and 12-20-01 "15. SIRA" also start with one row. Draw not-yet-spoken rows as dim outlines from t=0, as `compare`/`list` do now. (b) the "SIRA SENDE" question scene is a big line of text on an empty frame for 4-7 s, same layout in all six 12-19/12-20 Shorts, and the question has brought 0 comments on every post since 12-15. Give the scene 2-3 answer options as cards or jerseys (e.g. three player names to pick from) so the frame is full and answering is easy; keep it <= 3.5 s.
- [ ] PRIORITY office: framing. (a) bottom ~30-35% is brick floor in every frame of all twelve 12-15, 12-16, 12-18 and 12-19 Shorts: zoom the camera so faces and laptop text are ~1.4x bigger. (b) a standing character covers the desk prop (12-12-03, 12-14-03, 12-15-01: ops hides the laptop edge and her ponytail is cut by the frame): place her beside the desk, fully in frame. (c) long static beats: 12-15-02 (talk set) and 12-16-01 (one desk shot for all 6 beats, 21 s) barely move; add small idle motion and one push-in per Short, on the punchline. Same in 12-19-03 (opens with ~4 s of two standing people) and 12-18-03 (boss + Dev talk beat, ~5 s). (d) 3 people at the meeting table: the left ponytail and the outer hands are cut by the frame (12-18-02, 12-19-01), and "Zzz" is cut when Dev has the right seat (12-16-02; fine in the middle seat in 12-18-02). (e) 12-16-03, 12-18-01 and 12-20-01 open on a near-identical frame (Dev left, ops right, same blue wall, arms down): give the `talk` set 2-3 wall/prop variants (door with badge reader, corridor, window) and allow a start pose other than standing still. (f) 12-21 renders: laptop punchline text is ~30 px tall ("PAGE 2: BOSS (QUIET): I'LL TAKE CREDIT", 12-21-02) - too small on a phone, make laptop/whiteboard text >= 48 px; 12-21-03 ends on ~13.6 s of ops + Dev standing (two beats, almost no motion) and 12-21-02 on ~11 s of the same two-person meeting shot.
- [ ] packet terminal: the wrapped part of a command is drawn in the output colour, so it reads like a reply: "bank.example" in the hook of 12-19-02, "@203.0.113.53 / clinic.example" in 12-18-03. In `scene_terminal` only rows that start with "$" or ">>>" are green; remember which original line each wrapped row came from (as `hitset` already does) and colour the continuation rows of a command green too.
- [ ] packet + nba: the wider cards put text under the Shorts right-side buttons. Measured on 12-16: compare text ends at x=1015 (16-02), 988 (16-01) and chain notes at x=1024 (16-01, y~1200), while the old cards ended at x~964. Keep TEXT at x <= 940 for y >= 900 (card borders may go wider): shift the two cards left or wrap earlier. Still there on 12-17: chain labels "FACTORY SETTINGS" (12-17-01) end at x~1030, y~1150. Also on 12-18/12-19: nba stat labels end at x~997, y~1145 (12-18-03 "teknik: 1 maç daha"), packet compare "camera stays hidden" at x~971, y~1075 (12-19-03).
- [ ] packet `title`/`big` scene is static while long voice runs: "ON THE JOB" cards in 12-20-01 (~8 s, the voice walks through a wrong-mask failure) and 12-20-03 (~6 s, duplicate IP) show one icon + 2 lines the whole time. Add an optional `steps` list (2-3 short lines revealed on their words) and a slow push-in, so a long title beat keeps moving.
- [ ] packet: forced upper-case breaks technical names. compare heads show "IPV4/IPV6" (12-15-01) and "SNMPV2C/SNMPV3" (12-16-03), and the caption turns the case-sensitive community string into "MYS3CRET" while the terminal shows "MyS3cret". Add a keep-case list (IPv4, IPv6, SNMPv2c, SNMPv3, Wi-Fi...) and a per-word keep-case option for heads, node labels and captions.
- [ ] nba: new scene type "timeline" (years on a line with count-up) for record/history topics. Would have replaced stacked stat rows in 12-12-02, 12-12-03, 12-15-01 (Jordan 1991-93 / 1996-98) and 12-16-03 (Russell: 1959 and 1966 rows stand in for 8 titles in a row; 8 rings filling one by one would show it).
- [ ] nba: period-correct court. 12-17-03 tells a 1951 game on a modern court with a three-point line (the NBA added it in 1979-80). Add a `court` option to hide the three-point line, and a `timer` style "5:00" for game/overtime time: the same Short counts a shot-clock box 05 → 00 while the voice talks about 5-minute overtimes, two scenes before it says there was no shot clock. 12-17-03 is only a Buffer draft: re-render and upload it again before it is used.
- [ ] office: 2 new sets (kitchen with fridge/coffee machine, elevator) + poses (running, celebrating, hiding under desk), small and reusable only. Two jokes in two days needed the kitchen and were only spoken: 12-15-03 (queue for the coffee machine) and 12-16-03 (the fridge is never shown in a fridge-cam sketch). Also a `badge` text option per character: in 12-20-01 Dev signs in as a visitor but his badge still says DEV in every frame, so the joke is only spoken.
- [ ] all: smoother scene transitions (slide/zoom) instead of hard cuts, kept inside each scene file

Parked (lower value now): all: progress bar at top of the video (no evidence it is needed yet); packet terminal split variant (terminal top, diagram bottom; readability itself was solved on 12-16); packet animated background grid; nba Topik mascot reactions; per-channel music beds; Dev shirt colours/mug/headphones.

## Done
- [x] 2026-12-18 (daily review) fact check of the Shorts going out: nba 12-18-01 "83 Bam Adebayo, 2026" is correct (83 points vs Washington, 10 March 2026; NBA.com, NPR, CBS); nba 12-19/12-20 and packet 12-20 facts checked, nothing wrong.
- [x] 2026-12-18 (night studio) PRIORITY packet + nba half-empty frames: `compare` and `list` in pipeline/render.py and nba/render.py
  draw the cards/rows that are not spoken yet as dim outlines from t=0 (card: outline + readable head, body hidden; row: numbered
  outline + faint line) and light them up when their time comes; new optional `delays` field for packet compare + list (nba compare
  already had it; nba list too now). Scene 1 is capped: every card/row starts by 0.25 s, so all is fully on screen by ~0.5 s.
  Packet `journey` in scene 1: waiting stops, labels and notes drawn brighter. Checked: old-vs-new frames of synthetic hook/non-hook
  compare, list and journey scenes (both channels); 425 packet + 285 nba frames of the test episodes and the 12-16..12-20 Shorts:
  only compare/list (and scene-1 journey) frames changed; test previews of all 3 channels fine. nba `stat` rows still appear one by
  one (not in scope). Takes effect from the next renders; already-rendered videos were not re-rendered.
- [x] 2026-12-17 (daily review) end-card check: packet and nba 12-18 and packet 12-19 each end on 3 different layouts, nothing cut off; `journey` (12-19-01/02/03) reads clearly and fills the band.
- [x] 2026-12-17 (night studio) PRIORITY packet: new scene type `journey` in pipeline/render.py (fields in pipeline/SPEC.md):
  3-6 labelled stops on a snaking cable that fills the 320-1290 band, lit up one by one as the packet arrives; per-hop labels
  (NAT), way back, and a red X where a packet is dropped. New `camera` icon. First used in 12-19-01, -02 and -03. Checked: 4 demo
  maps (NAT, 6-stop traceroute, firewall drop, man in the middle), 249 frames of the old scene types pixel-identical to the
  previous renderer, test previews of all 3 channels. `flow` itself is unchanged: use `journey` when there are 3+ stops.
- [x] 2026-12-16 (night studio) PRIORITY all: end card varies. New pipeline/endcards.py shared by packet + nba, chosen by
  `cta.layout`: classic, side (button on top, big pointing mascot, optional speech bubble), teaser (upcoming topic), recap
  (1-3 check-marked lines). Missing text stops the render; the same layout as the previous Short prints a WARNING. Without
  the field, Short -02 gets `side`, the others `classic`. Checked: all layouts of both channels at 0.03 s and 1.5 s, packet
  test preview old vs new, nba + office test previews, one full packet render. Already rendered videos (12-16, 12-17 and
  the reserve drafts) keep the old card. Daily review: check that the next packet/nba day ends on 3 different frames.
- [x] 2026-12-15 (verified by daily review) packet + nba frame fill: compare, list, terminal and stat scenes of the 12-16 Shorts fill the band and are clearly bigger than on 12-15. Left over: `flow` height (in the packet-journey item) and text too far right (own item).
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
