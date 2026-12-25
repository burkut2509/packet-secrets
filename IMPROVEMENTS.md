# Studio improvements backlog (night studio task picks the top open item)

Rules: one item per run; only original drawings/sounds or MIT/Apache/CC0 code; never change voices, licences or
POSTING rules; after a change, render every channel's test episode with --preview, LOOK at the frames, and push only
if nothing regressed. Mark the item done with the date and a one-line note.

Channel priority (Kutay, 2026-12-09): Packet Secrets and nba1o1 are the core channels (Kutay will also film his own
content for them), so when two items are equally important, pick the Packet/nba one first. Just One Tiny Fix may be
replaced next week (chess, or an English NBA channel) — but its daily quality must NOT drop meanwhile; only avoid big
long-term investments that are specific to it.

## Open
- [ ] PRIORITY packet + nba captions: chunks still end on a word that needs the next one. Renders made with the 12-21 chunker
  still do it: nba 12-25-01 "TARİHİN EN" | ..., nba 12-24-0x "SENCE EN SERT", "SIRADAKİ OYUNCU", "OYSA SEZONUN"; packet 12-24-01
  "FORGET AND" | ..., "IT A GATEWAY,"; packet 12-25 (rendered 12-23) "ASKS DNS FOR", "YOUR SMART", "IF ONE WI-FI NAME", "THESE
  ADDRESSES ARE"; nba 12-26-01 "NOEL'DE EN ÇOK"; 12-24 renders: packet 12-26 "THROUGH ANY", "AND READS WHICH", "ABROAD WITH",
  "IT CAN SCAN YOUR", "THAT IS THE", "WAYS TO LOCK DOWN"; nba 12-28/12-29 "SIRADA İKİ OYUN", "2016'DA OY BİRLİĞİYLE", "LAKERS
  FİNALLERİNDEKİ", "HER UZATMADA", "BİR KURAL ÖĞRENMEK", "2008'DE YILIN"; packet 12-23 "THE RANGE YOUR", "ADDRESS IN THE", "SSH CHECKS THE", "I RAN THE". In
  pipeline/captions.py add a cost for a chunk that ENDS on an article/determiner/preposition/possessive/auxiliary/conjunction (the,
  a, an, your, my, its, in, on, of, to, at, for, and, or, did, is, was; Turkish en, bir, çok, daha, sence, oysa, ve, ile, her) so
  it moves to the next chunk. Check old vs new chunks on all packet + nba specs as on 12-21; muted viewers read only these.
- [ ] PRIORITY office: camera. (a) bottom ~30-35% is brick floor in every frame of every Short since 12-15, still in all three
  12-25 renders and all three 12-26 renders: zoom the camera so faces and laptop text are ~1.4x bigger. (b) joke text on laptop/whiteboard is ~40 px ("ASSIGNED
  TO: DEV", "USE BY: 18:00 TODAY", "1:1 MOVED TO DUCK" on 12-25; 12-23-02 clue ~25 px; 12-27-01 hook reveal "4,000 FILES
  CHANGED" ~20 px at ~2 s, i.e. the joke of the hook is unreadable on a phone): make it >= 48 px. (c) a slow push-in on
  every beat longer than 2.5 s (12-25-01 holds the same two-person `talk` frame ~4.7-7.1 s; 12-23-02 ~13 of 25 s on one standing
  shot). (d) framing leftovers: standing ops covers the desk prop; meeting table with 3 people cuts outer arms (12-24-02 boss and
  Dev hands at the edges); "Zzz" cut when Dev has the right seat. (e) `talk` set needs 2-3 wall/prop variants (door with badge
  reader, corridor, window). Smallest useful fix first: (a) + (b).
- [ ] packet terminal: (1) the wrapped part of a command is drawn in the output colour, so it reads like a reply (12-19-02
  "bank.example", 12-18-03): colour continuation rows of a command green too (remember which original line each wrapped row came
  from, as `hitset` does). (2) long raw error lines wrap into 6-7 small rows (12-21-03 openssl): per-line `trim` option showing
  "…" + the readable tail, highlighted. (3) the box is drawn at its final height from the first line, so a typing terminal is
  mostly an empty box (12-22-01, 12-22-03, 12-23-02 ~31.5 s, 12-23-03 ~21 s, 12-25-03 at 13.8 s: one command line in a full-height box): let the box grow with its lines. (4) the opposite on short output:
  packet 12-26-02 "THE MATH" sits in the top third with ~2/3 of the band empty for ~10 s, 12-26-03 "WHY IT WORKS" the same with a
  4-line box: centre a short terminal in the band and scale its font up (as the 12-14 fill rule meant) when it has <= 5 rows.
- [ ] packet + nba: text under the Shorts right-side buttons. Keep TEXT at x <= 940 for y >= 900 (card borders may go wider).
  Seen: compare right card text to x~1010 (12-23-01/02), chain labels x~1030 (12-17-01), nba stat labels x~997 (12-18-03).
- [ ] packet long static beats on half-empty frames: a slow push-in on every scene longer than 4 s would cover all of these, plus
  optional `steps` (2-3 short lines revealed on their words) for `flow` and `title`. Seen: 2-node `flow` 11-12 s (12-21-01/03),
  "ON THE JOB" `title` 6-8 s (12-20-01/03), cold-open terminal ~14 s unchanged (12-22-02), hook `chain` ~10 s (12-23-01), hook
  `title` ~8 s (12-23-02). 12-24 renders follow the RUNBOOK "Hold time" rule better (scenes change every ~5 s); 12-24-01 and
  12-24-02 still open on a small 2-line terminal / 2-node chain with the top and bottom thirds empty. 12-25 renders break the
  "Hold time" rule again: 12-25-01 `chain` "WHERE THE NAME GOES" ~5.6-20 s (only the NXDOMAIN tag changes), 12-25-03 `flow`
  "WHAT HAPPENED" ~27-40 s; the runbook rule alone is not holding, so the push-in is the next packet item after the chunker.
- [ ] packet: forced upper-case breaks technical names: compare heads "IPV4/IPV6" (12-15-01), "SNMPV2C/SNMPV3" (12-16-03), caption
  "MYS3CRET" for the case-sensitive "MyS3cret". Add a keep-case list (IPv4, IPv6, SNMPv2c, SNMPv3, Wi-Fi, iPhone, iperf3...) and a
  per-word keep-case option for heads, node labels and captions. nba too: tr_upper turns English names into "BİRD", "CELTİCS", "WİLLİAM" in captions (12-27-02/03); keep-case them.
- [ ] office: no-character frames. 12-26-01 shows the whiteboard alone on an empty wall ~4.9-9 s and then an empty room with only
  window + plant at ~9.4 s (~6 s of 21 s without a face). Until the camera item lands: whiteboard/prop beats show at least one
  character (or cut to a close-up of the prop that fills the frame), never an empty set (rule added to office/RUNBOOK.md).
- [ ] nba: new scene type "timeline" (years on a line with count-up) for record/history topics. Would have replaced stacked stat
  rows in 12-12-02, 12-12-03, 12-15-01 (Jordan 1991-93 / 1996-98), 12-16-03 (Russell 8 in a row) and 12-25-01 (Kareem MVPs 1971-1980).
- [ ] nba: period-correct court. Add a `court` option to hide the three-point line (added 1979-80) and a `timer` style "5:00" for
  game/overtime time. 12-17-03 (1951 game) is only a Buffer draft: re-render it before it is used.
- [ ] office: 2 new sets (kitchen with fridge/coffee machine, elevator) + poses (running, celebrating, hiding under desk), small and
  reusable only, and a `badge` text option per character (12-20-01 visitor badge still says DEV). Low priority while JOTF may be
  replaced (Kutay, 12-09).
- [ ] all: smoother scene transitions (slide/zoom) instead of hard cuts, kept inside each scene file

Parked (lower value now): all: progress bar at top of the video (no evidence it is needed yet); packet terminal split variant (terminal top, diagram bottom; readability itself was solved on 12-16); packet animated background grid; nba Topik mascot reactions; per-channel music beds; Dev shirt colours/mug/headphones.

## Done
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
