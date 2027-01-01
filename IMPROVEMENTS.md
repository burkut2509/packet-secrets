# Studio improvements backlog (night studio task picks the top open item)

Rules: one item per run; only original drawings/sounds or MIT/Apache/CC0 code; never change voices, licences or
POSTING rules; after a change, render every channel's test episode with --preview, LOOK at the frames, and push only
if nothing regressed. Mark the item done with the date and a one-line note.

Channel priority (Kutay, 2026-12-09): Packet Secrets and nba1o1 are the core channels (Kutay will also film his own
content for them), so when two items are equally important, pick the Packet/nba one first. Just One Tiny Fix may be
replaced next week (chess, or an English NBA channel) — but its daily quality must NOT drop meanwhile; only avoid big
long-term investments that are specific to it.

## Open
- [ ] PRIORITY 1 nba `stat` count-up shows WRONG numbers, now on a hook frame: 2027-01-05-02 (Rüya Takım) opens on "18 evet oyu /
  2 hayır oyu" at 0.3 s (real 56 / 13) - the frame a swiping viewer sees. Earlier: 12-30-02 "195 toplam sayı" (real 397) at ~7.4 s,
  12-30-01 "55 takım sayı rekoru" (real 186) at ~21.4 s, 12-31-02 "8" triple-doubles (real 41) at ~14.5 s. In nba/render.py make
  `count: false` the default (final value at once + a short pulse), keep count-up only with an explicit `count: true` and <= 0.5 s,
  never in scene 1. Rule added to nba/RUNBOOK.md meanwhile. Must be done before Short production restarts on 2027-01-08.
- [ ] PRIORITY 2 office: camera. (a) bottom ~30-35% is brick floor in every frame of every Short since 12-15, still in all 12-25,
  12-26 and 12-29 renders: zoom the camera so faces and laptop text are ~1.4x bigger. (b) joke text on laptop/whiteboard is ~40 px
  ("TIME ZONE: HAWAII", "JET ENGINE 10 HOURS" on 12-29; "1:1 MOVED TO DUCK" 12-25; 12-27-01 hook "4,000 FILES CHANGED" ~20 px): make
  it >= 48 px. (c) a slow push-in on every beat longer than 2.5 s (12-25-01 same `talk` frame ~4.7-7.1 s; 12-29-02 last `talk` beat
  ~5.6 s). (d) framing leftovers: standing ops covers the desk prop; 3-person meeting table cuts outer arms; "Zzz" cut on the right
  seat. (e) `talk` set needs 2-3 wall/prop variants. Smallest useful fix first: (a) + (b). Still in all three 12-30 renders (floor
  ~35% of every frame; laptop text "MUST HAVE: 1 EMOJI", "CERTIFIED LEVEL 1" ~40 px; whiteboard "MICROWAVE RULES" lines ~36 px), and in all
  three 12-31 renders (floor ~35%; laptop "QUIET ZONE", "NOISE: 92 dB", "SIGN GONE", "BOSS: SOUP" ~40 px; whiteboard "KETTLE RULES" ~36 px). Again in all three 2027-01-01 renders (floor ~30% of every frame; laptop "1:1 BOSS MON-FRI", "TOPICS: EVERYTHING",
  "SIZE: 6 INCHES", "DESK: MINE!" ~40 px; it is the punchline text in 01-01-02 and 01-01-03). Note: JOTF has the most views of the
  3 channels in the last 7 days (Buffer 12-18..12-24: 891-1,115 on 4 posts), so its look matters as much as the other two now.
  Again in all three 2027-01-02 renders (floor ~30-35%; laptop "PAYDAY = HOLIDAY", "BALANCE: $3.12", "PHONE ON CEILING FAN", "LABEL:
  BUILDING" ~40 px - the last two are punchlines). Smallest useful fix still (a) + (b).
- [ ] PRIORITY 3 packet terminal (promoted 2027-01-01: it is the hook or the longest scene in all three 01-01 Shorts, which go out 01-08): (1) the wrapped part of a command is drawn in the output colour, so it reads like a reply (12-19-02, 12-18-03):
  colour continuation rows of a command green too. (2) long raw error lines wrap into 6-7 small rows (12-21-03 openssl): per-line
  `trim` option showing "…" + the readable tail. (3) the box is drawn at its final height from the first line, so a typing terminal
  is mostly an empty box (12-27-01 at ~19.6 s, 12-27-03 at ~39.6 s, 12-25-03 at 13.8 s, 12-23-02, 12-22-0x: one command line in a
  full-height box): let the box grow with its lines. (4) short output: 12-26-02 "THE MATH", 12-26-03 "WHY IT WORKS", 12-27-02 "SAME
  BEACON, FIXED" (3 rows) leave ~2/3 of the band empty: centre a short terminal and scale its font up when it has <= 5 rows.
  (3)+(4) again in every 12-28 Short: 12-28-01 TTL lab (4 rows, ~15-26 s), 12-28-02 curl (3 rows, ~4-11 s), 12-28-03 psk.py (4 rows,
  ~24-35 s) all sit in the top fifth of the band with ~2/3 empty below; the terminal is now the weakest-looking packet scene.
  Again in 12-31-01: the HOOK is a 2-row terminal ("-67 dBm = 0.0000002 mW") in the top fifth at 0.3 s, ~3/4 of the frame empty, and
  the 5-row "THE REAL NUMBERS" terminal ~12-20 s fills only the upper third. Again 2027-01-01-01 (hook iperf3 4 rows in the top third,
  lower half empty at 0.3 s), 01-01-02 band.py and 01-01-03 hop.py (4 rows, ~2/3 of the band empty). Smallest useful fix: (4) centre + scale up short terminals.
  Daily review 2027-01-01: 01-01-03 hop.py terminal holds ~12-26 s (a 1-row box with a cursor until ~15 s, then 4 rows in the top third);
  01-01-02 band.py 4 rows ~19-28 s in the top third; tomorrow's Studio Short 12-22-01 curl (4-7 rows, ~24-33 s) the same. Do (4) first.
- [ ] studio/plan.py `--check`: flag a long video and a Short of the same channel within +-1 day whose titles share 2+ key words or whose
  closing questions name the same options. Seen: packet Short "Port Forwarding: Who Can Reach Your Camera?" 12-31 20:30 TR and the long
  "Port Forwarding Explained" 12-31 22:00 TR (same day, same topic); nba Short "Warriors 73-9" (question "Warriors mı, Bulls mu?")
  01-01 22:30 TR and the long "1995-96 Chicago Bulls" 01-01 21:00 TR (same question). Report only; never move a `done` entry. Rule added
  to QUALITY.md meanwhile.
- [ ] packet + nba long static beats (next after the 3 PRIORITY items; 2027-01-01 review: nba 01-01-03 opens on a full 3-row `stat` "17 blok / 12 sayı / 16 ribaund" unchanged ~0-11 s; Studio 12-23-02 "2.45 GHz" `title` hook ~0-12 s) on half-empty frames (nba: the big-number `title` too, e.g. 2027-01-01-03 "1973-74"
  ~9.4-18 s and 2027-01-01-01 "%89,9" ~19.9-27 s, both one line in the top third of the band): a slow push-in on every scene longer than 4 s, plus optional `steps`
  (2-3 short lines revealed on their words) for `flow` and `title`. The runbook "Hold time" rule alone is not holding: 12-27-01
  `chain` "THE ROUTE FROM YOUR SEAT" ~5-19 s (only the request/page tags move), 12-25-01 `chain` ~5.6-20 s, 12-25-03 `flow` ~27-40 s,
  12-25-02 "ON THE JOB" `title` (router icon + 1 line) ~30-35 s; earlier 2-node `flow` 11-12 s (12-21), cold-open terminal ~14 s (12-22-02).
  12-29 renders: 12-29-01 `journey` ~4-17 s, 12-29-02 `compare` ~16-28 s (only the 2nd card lights up), 12-29-03 4-row `list` ~21-37 s;
  nba 2027-01-02-01 hook `title` "1.192" ~0-7 s and 01-02-03 "NEREDEYSE SAYI" ~15-19 s (text in the top third, rest empty).
  Packet `title` hook: 12-29-01 opens on a ~150 px phone icon + one line, ~2/3 of the frame empty at 0.3 s (same in 12-28-01/02): a
  `title` scene needs a big subject drawing (icon >= 40% of the band width) — in scope here.
  12-31 renders: 12-31-01 `journey` "WALK THROUGH YOUR HOME" ~24-38 s (only the signal tag moves, 4 rooms static), 12-31-02 4-row
  `list` ~25-38 s; nba 2027-01-04-01 hook `title` "0-2 GERİDE" ~0-7.8 s (one line + subtitle, lower 2/3 empty) and 01-03-01
  "YİNE TAKAS" ~24-29 s. 2027-01-05-02 `title` "NBA'CİLER YASAK" ~8 s static (its review.md "accepted" it); 2027-01-05-01 "ALL-NBA üçüncü
  takım" one line in the top third.
- [ ] packet + nba: text under the Shorts right-side buttons. Keep TEXT at x <= 940 for y >= 900 (card borders may go wider).
  Seen: compare right card text to x~1010 (12-23-01/02), chain labels x~1030 (12-17-01), nba stat labels x~997 (12-18-03).
- [ ] packet: forced upper-case breaks technical names: compare heads "IPV4/IPV6" (12-15-01), "SNMPV2C/SNMPV3" (12-16-03), caption
  "MYS3CRET" for the case-sensitive "MyS3cret". Add a keep-case list (IPv4, IPv6, SNMPv2c, SNMPv3, Wi-Fi, iPhone, iperf3...) and a
  per-word keep-case option for heads, node labels and captions. nba too: tr_upper turns English names into "BİRD", "CELTİCS",
  "WİLLİAM" in captions (12-27-02/03), "YANİ WİLT" and "SENCE CHAMBERLAİN" in 2027-01-01-03; keep-case them.
- [ ] nba: new scene type "timeline" (years on a line with count-up) for record/history topics. Would have replaced stacked stat
  rows in 12-12-02, 12-15-01 (Jordan 1991-93 / 1996-98), 12-16-03 (Russell 8 in a row), 12-25-01 (Kareem MVPs 1971-1980) and
  12-30-02 (All-Star 2024 / 2025 / 2026 formats).
- [ ] nba: period-correct court. Add a `court` option to hide the three-point line (added 1979-80) and a `timer` style "5:00" for
  game/overtime time. 12-17-03 (1951 game) is only a Buffer draft: re-render it before it is used.
- [ ] jotf queue, before the Studio session uploads the rest (23 jotf Shorts in studio/queue.json still have no `done` (12-31 count), from 2027-01-06,
  10 of them rendered 12-11..12-18, before the moving-hook / desk-opening / same-arc rules of office/RUNBOOK.md): reorder only the
  not-yet-uploaded jotf entries (dates/times stay on the same slots, never touch an entry with `done`) so that no day has two Shorts
  opening on the same picture (e.g. boss + Dev standing on the blue `talk` set) or ending on the same picture. Seen in the uploaded
  part: 2026-12-31 16:00 (PTO, 12-31-01) and 20:15 (6-week change, 12-19-03) both open on boss left + Dev right on `talk`, and
  12-19-03 holds that one frame ~5 s (0.3-4.1 s), the static hook the 12-19 rule forbids. Again 2027-01-02 (already uploaded): 16:00
  (12-21-01 temp fix) and 20:15 (12-21-03 quick favor) both open on Dev alone at the desk, window + clock left, laptop right (09:00 / 09:10).
  Packet and nba are fully uploaded.
- [ ] office: the object the punchline is about is never drawn. 2027-01-01-02 "Second Monitor Approved... It's 6 Inches Wide" (Studio
  01-08 20:15, NOT uploaded yet): no small monitor appears in any frame; the "6-inch" screen is the normal laptop showing "HELLO" and then
  "17:00", so the joke only works through the voice. Smallest fix: a `mini_monitor` desk prop (a ~120 px screen beside the laptop that can
  carry 1-2 words) in office/render.py, then re-render 01-01-02 to the SAME path before the Studio session uploads it. If the prop is not
  ready by 01-07, leave the video as is (it is correct, just weaker). Rule added to office/RUNBOOK.md (punchline object on screen).
Parked (lower value now): office: 2 new sets (kitchen, elevator), new poses and a per-character `badge` text (12-20-01 visitor badge still says DEV; parked while JOTF may be replaced); all: smoother scene transitions (slide/zoom) instead of hard cuts (the push-in items come first); all: progress bar at top of the video (no evidence it is needed yet); packet terminal split variant (terminal top, diagram bottom; readability itself was solved on 12-16); packet animated background grid; nba Topik mascot reactions; per-channel music beds; Dev shirt colours/mug/headphones.

## Done
- [x] 2027-01-01 (daily review) Short production is paused, so it watched the folder-dated renders packet / office / nba 2027-01-01 (Studio
  01-08..01-09) and the not-yet-reviewed Studio Shorts of 01-02: packet 12-22-01 (4 steps), 12-22-03 (guest Wi-Fi), 12-23-02 (microwave);
  jotf 12-21-01 (temp fix), 12-21-03 (quick favor); nba 12-22-03 (Knicks adı), 12-23-01 (Dirk), 12-23-03 (flagrant) - 10 frames each.
  Facts re-checked: Irving's 1809 "History of New York" as Diedrich Knickerbocker; Dirk 9th pick 1998, 2007 MVP (first European), 14
  All-Star, 21 seasons, 2006 Finals 2-0 -> 2-4, 2011 4-2 + Finals MVP; flagrant 2 = immediate ejection, two flagrant 1 = ejection, 2 FT +
  ball; microwave ~2.45 GHz vs ch 1/6/11 centres 2412/2437/2462 MHz: nothing wrong. Changes: packet terminal -> PRIORITY 3 (count-up P1,
  office camera P2), new office punchline-object item + rule, packet "calculated" caption rule sharpened, nba hook-stat hold rule.
  Buffer (packet metrics 01-01 03:45, others 12-31 12:53): no new failed post (the 3 `error` posts are the old 12-28/12-29 ones).
  Studio-era Packet Shorts are far below the Buffer era after ~1.5 days (dBm 18, GPS-off 20, hotel login 8, ARP 20, Wi-Fi cracking 11)
  and the long videos have 1-5 views; nba holds (serbest atış 902, All-Star formatı 982, draft 473). Note for the weekly review (RUNBOOK.md).
- [x] 2027-01-01 (night studio) PRIORITY 1 longform engine v2 (night studio works on longform until 01-08, POSTING CURRENT RULE): `term` wraps long lines in the
  middle of a token, so numbers and words are cut across rows. packet-port-forwarding (on YouTube 12-31 22:00 TR) at ~240 s, conntrack:
  "dport=808" / "0 src=192.168.1.20", "sport=58706 dpor" / "t=8080"; at ~288 s curl: "Couldn't connec" / "t to server". In term2() in
  longform/engine/scenes.js: break only at spaces (then at = , / : as a fallback), indent continuation rows, and when a line still does not
  fit at >= 25 px, use the existing `focus`-style trim ("…" + readable tail) instead of a mid-word break. Test with `prev` on the
  port-forwarding cards (conntrack, curl) and dns-deep; check that no row starts or ends inside a number.
  DONE: scenes.js wraps `term` output itself (wrapL/termLay): rows break only after a space (fallback after = , / :), never inside a
  highlighted phrase; continuation rows are indented (line's own indent + 4); a token that still does not fit shows "…" + its tail.
  Font: whole lines when they fit at >= 32 px (column tables such as `iptables -L` at >= 25 px, so columns stay aligned), else the
  largest 25-42 px size at which the wrapped rows fit; a wrapped command keeps the command colour. build.py `prev` now also reports
  "term mid-word wrap" (a break between two letters/digits) and notes trimmed tokens. port-forwarding and dns-deep make_script.py no
  longer chunk lines at 80 chars (script.json regenerated: only `out` lines changed). `prev` on all 17 long-line cards of port-forwarding
  (conntrack, curl, tcpdump, iptables) and 5 of dns-deep: OVERFLOW [], no row starts/ends inside a number, stills looked at
  (conntrack now "dst=203.0.113.2" / "sport=58700 dport=8080 ..."; curl "... after 0 ms:" / "Couldn't connect to server").
  Left as is: `iptables -L -v -n` table (font would be < 25 px) still wraps at spaces, so its header row breaks the columns.
  Shorts previews (packet 12-08-01, office test-quick-sync, nba test-3-saniye) unchanged (no Shorts renderer touched).
- [x] 2026-12-31 (daily review) Short production is paused, so it watched what YouTube publishes today/tomorrow and had not been reviewed yet
  (10 frames each): packet 12-20-03 (ARP), 12-21-02 (Ethernet vs Wi-Fi), 12-21-03 (router "Not secure"); jotf 12-20-01 (visitor badge),
  12-20-02 (40 tabs); nba 12-21-02 (Lakers adı), 12-21-03 (koç itirazı), 12-22-02 (Warriors 73-9); plus the long videos Kobe and Port
  Forwarding. Facts re-checked: Kobe 81 vs Toronto 22 Jan 2006, 122-104, 28/46 FG, 18/20 FT, 60 in the 101-96 farewell at 37, traded for
  Divac; Warriors 73-9, 24-0, Curry 402 threes and unanimous MVP, 3-1 lead lost 3-4; Lakers Minneapolis 1947 / LA 1960, Jazz 1974/1979:
  nothing wrong. These old renders show the known, already-fixed defects (packet "ON THE JOB" title static ~10 s at 34-45 s in 12-20-03;
  jotf 12-20-01 static hook ~0-5 s and DEV visitor badge; nba empty "SIRA SENDE" text frames). New: longform `term` mid-word wraps
  (PRIORITY 1) and two same-day long/Short topic collisions (plan.py item + QUALITY.md rule). Buffer (metrics 12-31 12:53, packet 12-30
  21:15): no new failed post (the 3 `error` posts are the old 12-28/12-29 ones). Studio-era first-day views are lower than the Buffer era
  (jotf 76-139 vs 216-543, packet hotspot 31) and long videos have 0-4 views so far: too early, re-check on 01-02.
- [x] 2026-12-31 (night studio) PRIORITY 1 studio queue: never re-add a Short that is already on YouTube. Last night's PRIORITY 1 fix appended packet
  2026-12-28-01 (hotspot), jotf 2026-12-29-01 (reply by EOD) and nba 2027-01-02-03 (serbest atış) to the end of the queue, but all
  three were ALREADY PUBLISHED on YouTube: Buffer lists them as `sent` posts with via `network` (= uploaded in Studio, not by Buffer)
  on 12-29 22:00 UTC, 12-30 13:00 UTC and 12-29 20:00 UTC, with exactly the queue descriptions (the jotf one is plan.py's TAKEN
  12-30 16:00 slot). The daily review 2026-12-30 set their `done` to "ALREADY-ON-YOUTUBE" (+ `note`) so studio/auto.js skips them.
  Fix in studio/plan.py: before queuing, also read Buffer `sent` posts with via `network` for each channel and treat an episode as
  posted when its description's first ~60 characters match; never clear a non-empty `done`. Re-run plan.py in dry mode and check
  that no queued entry matches a network post.
  DONE: studio/plan.py now takes `--buffer <file>` (Buffer list_posts output or a trimmed list) and counts an episode as posted when
  the first 60 characters of its description (spec youtube.description, whitespace collapsed, case ignored) match a `sent` post with
  via `network`. Done entries of the current queue.json are kept verbatim on their slots (their slots are taken, never re-planned or
  cleared), new entries get title/desc/file from the spec, and it refuses to write if a queued entry matches a network post. New
  `--check` mode checks the existing queue.json alone; `--dry` writes nothing. Tested with Buffer sent posts since 12-20 (15 network
  posts): `--check` on queue.json -> 0 problems; same queue with the 3 ALREADY-ON-YOUTUBE marks cleared -> exactly those 3 flagged;
  `--dry` re-plan -> 148 entries, 0 problems, the 3 never queued again. Test previews (packet 12-08-01, office test-quick-sync, nba
  test-3-saniye) looked at: unchanged (no renderer touched). Ahead-buffer skipped per POSTING CURRENT RULE (Short production paused
  until 2027-01-08; Buffer had 0 scheduled posts on all 3 channels).
- [x] 2026-12-30 (daily review) no new Shorts were rendered today (Short production paused until 01-08), so it watched what YouTube
  Studio publishes today and tomorrow (10 frames each, 15 Shorts): packet 12-29-01, 12-31-01, 12-19-02, 12-19-03, 12-20-02; jotf
  12-30-01, 12-31-01, 12-19-02, 12-19-03; nba 2027-01-03-01, 12-19-02, 12-19-03, 12-20-01, 12-20-02, 12-20-03. Facts re-checked for
  the old ones: 3 seconds defense since 2001-02 with zone allowed, ABA 3-point line 1967 / NBA 1979-80, Chris Ford first NBA three
  12 Oct 1979; Giannis 15th pick 2013 at 18, MVP 2019 + 2020 and DPOY 2020, G6 20 Jul 2021 Bucks 105-98 Suns, 50/14/5 blk, first
  Bucks title since 1971; NCAA dunk ban 1967-1976 (~1,500 injuries cited, NCAA News + Mental Floss); clear path = 2 FT + ball: nothing
  wrong. The old 12-19/12-20 renders (made before the 12-18 dim-outline, 12-23 question-card and 12-19 moving-hook fixes) show the
  defects those fixes removed: nba empty "SIRA SENDE" text frames ("HANGİ PİVOT?", "EN İYİ SMAÇÇI?" ~4 s), packet lists/compares
  revealed one row/card at a time, jotf 12-19-03 static ~5 s opening. They are already uploaded, so nothing to do except the jotf
  queue item. Broken: the 3 Shorts re-queued last night are already on YouTube (new PRIORITY 1; `done` set to ALREADY-ON-YOUTUBE
  so they are not uploaded twice). No new failed Buffer post (the 3 `error` posts are the old 12-28/12-29 daily-limit ones).
- [x] 2026-12-30 (night studio, longform engine per POSTING CURRENT RULE) v2 `term` was a frozen frame: the command appeared in ~0.2 s, all
  output in ~0.6 s, then nothing moved for the rest of the beat. New term2() in longform/engine/scenes.js (v2 only, page.html/v1 untouched):
  command typed with a blinking cursor (0.4-1.0 s), output lines fade in one by one (all visible by ~2.6 s), `hl` words glow softly once
  everything is shown, and the box pushes in 3 % over the beat. Tested: `prev` firewall-v2 (67 cards) + jordan-v2: OVERFLOW [], final stills
  unchanged; motion frames of cards 11 and 31 at 0.15-9.5 s looked at. Re-running `film` re-renders term cards (hash includes scenes.js).
- [x] 2026-12-30 (night studio) PRIORITY 1 studio queue: 3 finished Shorts are in NO queue. Their Buffer posts failed (limit) and studio/plan.py dropped them
  (its inventory must have counted the failed post as posted): packet 2026-12-28-01 "hotspot" (Buffer 6b2f0934, error 12-28 23:57),
  office 2026-12-29-01 "reply by EOD" (Buffer 6b2dc7a4, error 12-29 12:41 UTC), nba 2027-01-02-03 "serbest atış" (Buffer 6b307fb7,
  error 12-28 22:14 UTC). Append them to studio/queue.json at the END of each channel's queue (next free slot of that channel's
  SLOTS after its last entry; never move an entry that is already `done`), and make plan.py treat a post with status `error` as
  not posted. Do not touch the Buffer posts. (daily review 2026-12-29)
  DONE: appended to the END of each channel's queue in studio/queue.json (no `done` entry moved): packet 2026-12-28-01 -> 2027-01-14 01:30,
  jotf 2026-12-29-01 -> 2027-01-13 20:15, nba 2027-01-02-03 -> 2027-01-18 13:00 (title/desc from each spec.json, src "spec"; files exist in pinned
  commit 75949b3). Buffer confirms all three posts have status `error` (untouched). studio/plan.py now counts only sent/studio posts and
  ignores error/failed/draft explicitly (posted()). The other Buffer error posts (packet 12-16-01, 12-17-02, nba 12-16-01) were already queued.
- [x] 2026-12-29 (daily review) watched the new renders packet 2027-01-01, office 2027-01-02, nba 2027-01-05 (11 frames each) and
  fact-checked them: packet 01-01 (single-radio repeater halves throughput; ch 6 = 2437 MHz, 36 = 5180, 149 = 5745; classic Bluetooth
  79 x 1 MHz 2402-2480 MHz, 1600 hops/s, Wi-Fi ch 6 covers 21 of them), nba 01-05 (Petrović 112 pts for Cibona 1985, 60th pick 1986,
  7.6 ppg first Portland year, 22.3 ppg Nets 1992-93, All-NBA 3rd team 1993, died 7 June 1993 at 28, no. 3 retired; FIBA April 1989
  vote 56-13 with the US against, Seoul 1988 bronze after 82-76 to the USSR, Barcelona 8-0 and 117-85 final; Stockton 15,806 ast,
  3,265 stl, 9 straight assist titles, 1,504 games, all games in 17 of 19 seasons): nothing wrong. Problems: nba 01-05-02 hook frame
  shows count-up values 18/2 instead of 56/13 (count-up item -> PRIORITY 2); packet 01-01-01 calls a netns/htb simulation of an
  extender "real output · my lab" (rule added to RUNBOOK.md). Posting moved from Buffer to YouTube Studio (studio/queue.json);
  Buffer now has no scheduled post and 3 failed ones (packet 12-28, nba 12-28, office 12-29) that are in no queue (new PRIORITY 1).
  All 9 review.md files list Watch 1/2/3 (all 3 packet stopped after Watch 1: "not needed").
- [x] 2026-12-28 (daily review) watched the new renders packet 12-31, office 2027-01-01, nba 2027-01-03 + 01-04 (10 frames each) and
  fact-checked them: packet 12-31 (-67 dBm = 2e-7 mW, +20 dBm = 100 mW, 3 dB ~ half / 10 dB = tenth; 5G UC / UW / 5G+ = mid-band/mmWave,
  "5G" icon over an LTE-anchored link; airplane mode: cellular off, Wi-Fi/Bluetooth may go back on, GPS only receives), nba 01-03 (Dončić:
  Real Madrid debut at 16 in 2015, EuroLeague MVP at 19 in 2018, drafted 3rd by Atlanta and traded for Trae Young, ROY 2019, 33.9 ppg
  2023-24, 73 vs Hawks Jan 2024, traded to the Lakers 2 Feb 2025; Bogues 1.60 m, 12th pick 1987, 14 seasons, 6,726 ast, 39 blk incl.
  Ewing, Hornets records 5,557 ast / 1,067 stl, no. 1 retirement per the spec's 2026 news sources; lane 6 ft -> 12 ft 1951 (Mikan) ->
  16 ft 1964 (Wilt)) and nba 01-04 (Wade 5th pick 2003, 2006 Finals 0-2 then 4-0, G3 down 13 with ~6 min left, 98-96, 34.7 ppg, Finals
  MVP; backboards against balcony fans, wire then wood then glass; Bubba Wells 6 fouls in 2:43 on 29 Dec 1997, Don Nelson's hack-a-Rodman,
  Rodman 9/12 FT, Bulls 111-105, Dick Farley 5 min 1956): nothing wrong. No failed Buffer post (12-21..12-28; 1 post/day/channel).
  Packet's 12-28 post is due 00:57 Belgrade (67 min past W3; inside the +2 h 30 stretch, and the 12-28 Packet run moved 12-31 back to W2).
  Evidence added to P1/P2; packet terminal promoted to PRIORITY 3 (it is now the hook of 12-31-01).
- [x] 2026-12-28 (night studio) PRIORITY packet + nba captions: chunks no longer end on a word that needs the next one. pipeline/captions.py
  (shared by pipeline/render.py and nba/render.py) adds (d) a cost for a chunk that ends inside a sentence on an article/determiner/
  possessive ('s)/preposition/conjunction/subject pronoun/auxiliary or object-taking verb (the, a, your, its, in, of, to, with, and, if, I,
  is, can, says, sends...), on a bare number before its unit, and in Turkish on en, bir, çok, daha, sence, ve, ile, her, da/de, ki, bu/şu/o,
  neden, kaç, ancak, sonraki... (soft cost for -ki/-dığı/genitive/-an participles); Turkish postpositions (sonra, önce, için, gibi, kadar,
  göre...) stay with the word before them; an acronym keeps its noun ("IP | addresses", "NBA | maçında") and a split name costs more
  ("RANDY | SMITH'İN"). Old vs new chunks on all packet + nba specs: chunks ending on such a word inside a sentence 780 -> 242 (packet,
  the rest are mostly forced by the 900 px / 4-word limit) and 158 -> 28 (nba); e.g. "I SCANNED A | WI-FI QR CODE" -> "I SCANNED | A WI-FI
  QR CODE", "IT SENDS THEIR | IDS AND SIGNAL | STRENGTHS TO" -> "IT SENDS THEIR IDS | AND SIGNAL STRENGTHS | TO APPLE'S OR GOOGLE'S",
  "HER GÜN BİR | BASKETBOL HİKÂYESİ | İÇİN ABONE OL" -> "HER GÜN BİR BASKETBOL | HİKÂYESİ İÇİN ABONE OL". One-word chunks 5 -> 28 (packet)
  and 31 -> 36 (nba), nearly all after a comma/full stop ("SUBSCRIBE, |", "NEXT, |"). Still allowed to fit the width. Test previews of all 3
  channels fine (office not affected). Takes effect from the next renders; nothing already rendered was re-rendered.
- [x] 2026-12-27 (daily review) watched the new renders packet 12-29, office 12-31, nba 2027-01-02 (11 frames each) and fact-checked
  them: packet 12-29 (Wi-Fi positioning via Apple/Google, tens of m vs cell hundreds of m, `_nomap` opt-out; WIFI:T:WPA;S:;P:; QR
  format; WPS PIN 8 digits with checksum = 10^7, halves 10^4 + 10^3 = 11,000, Viehböck 2011, iOS never had WPS, Android 9 removed it),
  nba 01-02 (A.C. Green 1,192 games 19 Nov 1986 - 18 Apr 2001, passed Randy Smith's 906 on 20 Nov 1997, Red Kerr 844, 4 teams, 3 Lakers
  rings, teeth lost to a J.R. Reid elbow early 1996 and played masked; Duncan: sister in the 1988 Olympics, Hurricane Hugo 1989, 1997
  no. 1 pick, 19 seasons, 5 rings, 3 Finals MVP, MVP 2002/2003; fouled player shoots since 1924, injured shooter's replacement chosen
  by the opposing coach): nothing wrong. Office no-character item closed: 12-29..12-31 keep a face in every beat (rule stays in
  office/RUNBOOK.md). No failed Buffer post (12-20..12-27). Evidence added to P1/P2/P3; packet `title`-hook note added to P3.
- [x] 2026-12-26 (daily review) watched the new renders packet 12-28, office 12-30, nba 2027-01-01 (10 frames each + question-card
  timing on nba 01-01-03: all 3 cards on by ~22.5 s, fine) and fact-checked them: packet 12-28 (hotspot TTL 64 vs 63 one hop more;
  curl (60) expired certificate, 3 checks name/date/signer; WPA2 PSK = PBKDF2 with the SSID as salt, so "HomeWiFi" vs "HomeWifi" is
  a different key), nba 01-01 (Nash 4 x 50-40-90 2006/08/09/10, 89.9% FT in 2006-07, 15th pick 1996, MVP 2005-06, HOF 2018; 3 referees
  tried 1978-79, back to 2 in 1979-80, permanent 1988-89; Elmore Smith 17 blocks 28 Oct 1973, blocks counted from 1973-74, Manute Bol
  15 twice, Shaq 15 in 1993): nothing wrong. No failed Buffer post (12-19..12-26). Packet metrics again only refreshed 12-25 23:26
  (others 12-26 14:13). Backlog evidence refreshed (captions, office camera, terminal); P3 widened to nba `title`; office rules added
  (same-day arc repeat, premise weighting from Buffer views).
- [x] 2026-12-25 (daily review) watched packet 12-25 + 12-27, office 12-25 + 12-29, nba 12-25 + 12-30 + 12-31 (10 frames each) and
  fact-checked the newest renders: packet 12-27 (GEO 35,786 km, 4 legs at light speed = 477 ms vs LEO 550 km 7.3 ms; Apple "Weak
  Security" for WEP/WPA/TKIP/WPA-WPA2 mixed; carrier/operstate lab), nba 12-30 (Pistons 186-184 Nuggets 13 Dec 1983, 3 OT, 370 total,
  Vandeweghe 51, Thomas 47, English 47, Long 41; All-Star 2024 East 211-186, 2025 four teams to 40, 2026 USA Stars/Stripes/World;
  Ben Wallace undrafted 1996, 4 DPOY like Mutombo and Gobert, HOF 2021, no. 3 retired 2016) and nba 12-31 (Yao no. 1 pick 2002 without
  US college, 2.29 m, 250 games missed in his last 6 seasons, retired 2011 at 30, 8 All-Star, HOF 2016; Robertson 1961-62 30.8/12.5/11.4
  with 41 triple-doubles, Westbrook 42 in 2016-17; Jerry West logo, Alan Siegel 1969): nothing wrong. No new failed Buffer post (last
  errors 12-16/12-17, daily limit). Buffer metrics for Packet Secrets were last refreshed 12-24 18:57 (other channels 12-25 09:34), so
  the 12-25 00:00 Packet post shows 0 views: lag, not a failure. New item: nba count-up in-between values; rule added to nba/RUNBOOK.md
  (the hook picture shows the subject of the hook) and a views note to RUNBOOK.md for the 12-28 weekly review.
- [x] 2026-12-25 (night studio) PRIORITY nba duplicate topic: the night studio's reserve draft nba/episodes/2026-12-29-02 "Basketbol Topu Neden Turuncu? Önce
  Kahverengiydi" repeats nba 2026-12-17-01, already POSTED 12-17 (1,062 views): same facts (koyu kahverengi deri, Tony Hinkle,
  1958 NCAA, ABA üç renkli top) and the same question (kahverengi / turuncu / üç renkli). Never give this draft a slot; next nba
  run: mark the Buffer draft "DUPLICATE - do not use" (or delete it) and move nba/topics.json entry "Basketbol topu neden turuncu?
  (kahverengi deri, Tony Hinkle ...)" to `done` as a duplicate. Cause: topics.json had the same topic twice (lines ~173 and ~432).
  Small tool, same run: nba/render.py (or a tiny nba/check_dupes.py) warns when a new spec's title/topic shares 2+ key words with any
  earlier nba spec title (rule added to nba/RUNBOOK.md).
  Done 2026-12-25: Buffer draft 6b2ca575 (12-29-02) text now starts "DUPLICATE - do not use (same Short as nba 2026-12-17-01...)" and
  stays a draft; both topics.json entries were already in `done`, the 12-29-02 entry now carries a DUPLICATE note. New nba/check_dupes.py
  (key words of title + topic, Turkish lower-case, generic words dropped, suffixes folded to 5 letters; 2+ shared = WARNING) against
  every other nba spec title and every `done` entry; `--text "..."` checks an idea, `--all` lists every spec vs earlier ones.
  nba/render.py calls it before the voice step (warning only). `--all` over 69 specs gives 5 hits: the real duplicate (12-29-02 ~ 12-17-01)
  and 4 same-player/same-record pairs (Adebayo 83 ~ Kobe 81, Curry x2, Kareem ~ Jordan MVP, flagrant ~ 6 faul), i.e. what the 7-day rule
  wants a human to look at. Tonight it already caught Jokić "41. sıra" (done 12-10) and goaltending (12-12-01) as ideas. Rule added to
  nba/RUNBOOK.md. Test previews of all 3 channels unchanged (packet/office renderers not touched).
- [x] 2026-12-24 (daily review) fact check of the newest renders: packet 12-26 (SOS = no own-carrier network, emergency calls via
  any carrier; FSPL at 10 m 60.1 dB at 2.4 GHz vs 66.8 dB at 5.2 GHz, 6.7 dB = 4.7x; IoT VLAN/ipaddress lab), nba 12-28 (2009 draft
  Rubio 5 / Flynn 6 / Curry 7; MVP 2015-16, unanimous 2016; 4,000 threes March 2025 vs Ray Allen 2,973; Finals 2-3-2 1985-2013 = 29
  Finals, Auerbach 1984, 2-2-1-1-1 from 2014; NBA held ball = jump at the nearest circle, FIBA arrow) and nba 12-29 (Ginóbili 57th pick
  1999, 4 rings, 6MOY 2008, EuroLeague 2001 + Olympic gold 2004 + NBA title like Bill Bradley, HOF 2022; Hinkle / 1958 orange ball,
  ABA ball under Mikan 1967; 8-second rule since 2001-02, deflection by the defence = no violation): nothing wrong. nba 12-26-01 cta
  re-render confirmed. Problem found: nba 12-29-02 duplicates the posted 12-17-01 (new PRIORITY item). No new failed Buffer post (last
  error 12-17, daily limit). Watch loops: packet 12-26 and nba 12-28-03 stopped after Watch 1 ("not needed").
- [x] 2026-12-24 (night studio) PRIORITY nba 2026-12-26-01 (Noel rekoru, Buffer post SCHEDULED 12-24 22:14 Belgrade): the cta caption reads "EN Bİ EY
  HİKÂYESİ" for the last ~2 s, because its `say` has the phonetic "En Bi Ey" and the scene has no `show`. Before 12-24 22:00: add
  `"show": "Her gün bir NBA hikâyesi için abone ol."` to the cta of nba/episodes/2026-12-26-01/spec.json, re-render to the SAME path
  (as on 12-10), check duration within ±1 s, LOOK at the 25-29 s frames, run nba/check_audio.py, check the raw URL is 200. Do not
  touch the Buffer post. Then (small, same run) make nba/render.py print a WARNING when a caption chunk contains a known phonetic
  spelling (EN Bİ EY, VİLT, ÇEMBIRLEYN, YOKİÇ, TANDIR, NAGITS...) so a missing `show` is caught at render time.
  Done 2026-12-24: cta `show` added, re-rendered to the same path (29.3 -> 28.6 s after a `take: 2` on cta + question; the first
  take was 27.1 s), check_audio WER 0.05, cta frames read "BİR NBA HİKÂYESİ", raw URL 200, Buffer post untouched. nba/render.py now
  prints "WARNING: phonetic spelling in the caption of scene N" (list PHONETIC, ~90 spellings taken from the say/show pairs of all
  nba specs) before the voice step; across all nba specs it fires only on the old 12-26-01 cta. Test previews of all 3 channels unchanged.
- [x] 2026-12-23 (daily review) fact check of the newest renders: nba 12-26 (Bernard King 60 on 25 Dec 1984, Nets 120-114; first
  Christmas game 1947 Knicks 89-75 Providence; Wilt 59 in 1961, Jokić 56 in 2025; Mutombo 3,289 blocks 2nd, 8 All-Star, 18 seasons,
  4 DPOY tied with Wallace and Gobert; Celtics parquet 1946, 247 panels, 988 bolts, ~$11,000), nba 12-27 (Carter 22 seasons, 8 teams,
  4 decades, last game at 43 on 11 Mar 2020; Bird MVP 1984-86 and the first three 3-point contests 1986-88; Naismith 1891, 13 rules,
  9 a side, William Chase the only basket, 5 a side from 1897) and packet 12-25 (NXDOMAIN vs not responding, 2.4 GHz-only plugs,
  Facebook BGP withdrawal 4 Oct 2021, ~6 h): nothing wrong. Only defect: nba 12-26-01 cta caption "EN Bİ EY" (new PRIORITY item).
  No new failed Buffer post (last errors 12-16/12-17, daily limit). All 12 review.md files list the watches (nba 12-26-03 only 2).
- [x] 2026-12-23 (night studio) PRIORITY nba: half-empty frames in `stat` and the closing-question scene (nba/render.py). Do (b) first: it is on every Short.
  (b) the "SIRA SENDE" question scene is still a 2-line text frame on an empty background for ~4-7 s in EVERY Short since 12-19,
  incl. all three 12-25 renders (12-25-01 "KAREEM? SHAQ? HAKEEM?" 30.0-34.3+ s, 12-25-02 "SHAQ? WALLACE? DRUMMOND?" 27.7-31.7+ s,
  12-25-03 "100? 73? 11?" 28.0-32.0+ s). Buffer 12-15..12-21: 0 comments on every nba post, engagement 0-0.33%. Give the scene
  2-3 answer options as cards or jerseys (the options are already in the spec text, e.g. three player names), full frame, <= 3.5 s.
  (a) `stat` rows still appear one by one (left out of the 12-18 compare/list fix): 12-25-01 shows only "6 şampiyonluk" in the top
  third at ~17 s, 12-25-03 only "73 sayı fark" at ~8 s; earlier 12-19-03, 12-21-02, 12-23-02 the same. Draw not-yet-spoken rows as
  dim outlines from t=0, as `compare`/`list` do.
  Done 2026-12-23: (b) new `question` scene in nba/render.py (also used automatically for an old `title` with big "A? B? C?"):
  2-3 full-width A/B/C answer cards, the spoken name's card lights up (caption timing), pulsing "YORUMLARA YAZ"; all cards on by
  ~0.3 s. (a) `stat` rows not yet spoken are dim outlines with a "?" and a dim label from t=0 (first scene: all rows by ~0.5 s).
  Checked on test-3-saniye (question + 3-row stat added) and the 12-27 nba Shorts; packet/office test previews unchanged.
- [x] 2026-12-22 (daily review) fact check of the newest renders: nba 12-25 (Kareem 6 MVP 1971-1980 vs Jordan 5 1988-1998, 6 rings,
  19 All-Star, 38,387 pts, 1971 Finals MVP as Lew Alcindor, 1985 Finals MVP at 38 = oldest; Shaq FT 52.7%, 11,252 attempts, 5,317
  misses, 2016 away-from-play rule; Grizzlies 152-79 Thunder 2 Dec 2021, 73 pts, bench 93, old record Cavs 148-80 Heat 1991, Morant
  out) and packet 12-24 (169.254/16 APIPA, locally-administered MAC bit, iperf3 570 MBytes = 478 Mbit/s): nothing wrong. No new
  failed Buffer post (last errors 12-16/12-17). No night-studio commit on 12-22: the three PRIORITY items did not move.
- [x] 2026-12-21 (daily review) fact check of the newest renders: nba 12-23 (Dirk: 9th pick 1998, 2007 MVP first from Europe,
  14 All-Star, 21 seasons Dallas, 2006 Finals 2-0 then 2-4, 2011 4-2 + Finals MVP; Jordan: Larry 45 -> 23, 14 Feb 1990 at Orlando
  no. 12 and 49 pts, 1995 no. 45, Nick Anderson, back to 23 in Game 2 with 38; flagrant 1/2 penalties and two F1 = ejection),
  nba 12-24 (Rodman 1,68 -> 2,01, 25 at the 1986 draft, 27th pick, 7 straight rebound titles, 5 rings, 2 DPOY; Magic 16 May 1980
  42/15/7, 123-107; Klay 14 threes in 27 min, 52 pts, 5/36 before, 10 in a half, Curry 13 in 2016, 149-124) and packet 12-23
  (arping/neigh lab, 2.4 GHz channel centres, SSH host-key warning): nothing wrong. No new failed Buffer post (last errors 12-16/12-17,
  daily-limit). All twelve review.md files list Watch 1/2/3.
- [x] 2026-12-21 (night studio) PRIORITY packet + nba caption chunker: new shared pipeline/captions.py, used by
  `caption_chunks` in pipeline/render.py and nba/render.py. Picks the split with the lowest cost over the whole sentence
  (small dynamic program): (a) a negation stays with its word (Turkish negated verbs -maz/-mez/-madı/-mıyor/-mamalı...,
  değil, yok keep the word before them; not/never/no/hiç/asla keep the word after them; "GENELDE HÜCUM | FAULÜ ALAMAZ."),
  (b) one-word chunks cost extra, so 4 words split 2+2 and a 1-word sentence joins its neighbour; (c) a chunk must fit 900 px
  at >= 64 px in the caption font, else it is split. Checked on all 46 packet + 46 nba specs (old vs new chunks): one-word
  chunks 624 -> 23 (the rest are single words too wide to pair, e.g. "KNICKERBOCKERS", "BASKETBOLUN"), chunks that drew
  below 64 px 150 -> 0; test previews of all 3 channels fine (office not affected). Takes effect from the next renders;
  already-rendered videos (incl. nba 12-16-01) were not re-rendered.
  Same night, after the nba extra-day renders: a border between two capitalised words ("SAN | ANTONIO") and inside "üst üste"
  costs extra, and Turkish ordinals ("6. maç", "27. sıra") no longer count as a sentence end. First used in nba 2026-12-24-0x.
- [x] 2026-12-20 (daily review) fact check of the 12-22 nba Shorts (Iverson: #1 pick 1996, ROY 1997, 4 scoring titles, 2000-01 MVP 31.1 ppg, 56 wins 1st in East, 48 pts in Finals G1; Warriors 73-9, 24-0 start, Curry 402 threes and first unanimous MVP, Bulls 72-10, 3-1 Finals comeback; Knickerbocker = Irving's 1809 pen name, 1946 names in a hat) and packet 12-22 (iPhone Wi-Fi Assist / Samsung Switch to mobile data paths, guest-network isolation lab): nothing wrong. Office moving-hook rule verified: all three 12-23 Shorts change picture by ~1.5 s. No failed Buffer post since 12-17.
- [x] 2026-12-19 (daily review) fact check: nba 12-19-01 (SGA: 11th pick 2018, traded same night; 32.7 ppg, MVP, title, Finals MVP; G7 103-91, 29 pts 12 ast; 4th player after Kareem 1971, Jordan, Shaq 2000), nba 12-21-01 (Adebayo 83, 150-129, 36/43 FT), 12-21-02 (Lakers: Minneapolis 1947, LA 1960; Jazz 1974/1979), 12-21-03 (coach's challenge since 2019-20, +1 if the first succeeds, timeout kept) and the packet 12-21 lab outputs: nothing wrong.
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
