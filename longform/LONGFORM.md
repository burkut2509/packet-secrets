# Long-form videos (16:9, 8–12 min) — Packet Secrets labs + nba1o1 "Efsaneler"

Schedule (Kutay, 2026-12-28): one long video per channel every 2 days, both channels on the same days:
Mon 28 Dec, Wed 30, Fri 1 Jan, Sun 3, Tue 5, … (days since 2026-12-28 is even).
Upload: NOT via Buffer. When finished, send Kutay the files (video, thumbnail, a text file with title,
description, chapters, tags) and a short note; he uploads them together with Claude in YouTube Studio.

Extra night run (Kutay, 2026-12-29): every night at 05:17 Istanbul an extra episode per channel is made for the
reserve (longform/RESERVE.md), max 4 unuploaded reserve episodes per channel. Two tasks share the topic lists, so:
CLAIM a topic first — move it from "next" to "claimed" with date + task name in topics.json, commit and push
immediately (pull --rebase and pick another topic if the push races). Never take a claimed topic.

Long jobs: a background process is killed a few minutes after the reply ends. Run tts/frames in the background
but keep the turn alive (poll with sleep loops ≤ 9 min per call) until everything is finished and sent.

## ENGINE V2 — REQUIRED FOR EVERY NEW EPISODE (2026-12-30, Kutay: "highest quality")
The first four episodes looked like slides: words on an empty background that froze after one second. That is over.
Put `"engine": 2` in script.json and use the drawn, always-moving scenes. Reference episode: longform/nba/2026-12-30-jordan-v2
(script.json + make_v2.py) — read it before writing cards.
Steps: `tts` → `qa` (nba) → `prev <ids>` → `film` → `thumb`. **`film` replaces `frames` + `asm`** (also when your task text still
says frames/asm): it renders 30 fps continuous motion (~25 min for 8 min of video on 2 CPUs, resumable: run it again), adds the
music bed and sound effects from music.py (synthesised by us, no licence needed; never use downloaded music) and muxes.
Keep the turn alive while it runs. If anything looks wrong, fix the scene in scenes.js, never go back to v1.

### Scenes (all take head, big, sub, size; optional `bg`: arena | street | diamond | tech)
player object = {team, num, surname, skin: light|medium|dark (match the real player), bald, hair (#hex)}; teams: abbreviations in
`TM` in scenes.js, or [shirt, trim]. Shirt number must be the one worn for that team in that year (verify it). GEN = grey, unnamed.
- nba: `shot` {player, def, board, miss, rel} · `dunk` {player} · `dribble` {player, def} · `duel` {a, b} · `cheer` {players, trophy} ·
  `walk` {player, away} (arrival / farewell) · `bench` {player} · `roster` {items: [player + name, role]} · `trophies` {items:[{y,t}], on,
  ring} · `bars` {items:[{v,l,hl}], dec} (season averages, comparisons) · `route` {stops:[{x,y,t,s}]} (cities; x 250-1650, y 380-680) ·
  `clock` {from,to} · `bat`. board = {a,b,sa,sb,clock:[3,0],per,at}; a score that changes is [before, after].
- packet: `term` + `where` {on, nodes:[{id,t,s}], link: true only if they really form a chain} (which machine we are typing on; font grows by itself, ≥ 25 px or wrap) ·
  `seq` {hosts:[{t,s}], msgs:[{f,t,l,hl,drop}], on} (packet ladder; use it whenever two machines talk) · `pkt` {fields:[{n,v,w}], hl}
  (inside a packet) · `topo` with `pkts` [[from,to,label,"drop"?]] (they keep travelling).
- any text card (big, stats, bullets) needs `art`: trophy ring ball medal{t} calendar{m,d,y} jersey{team,name,num} mic star q |
  router shield{bad} lock{open} server laptop phone globe. chapter/title: `player` + `pose` (nba) or `art` (packet).
- Need something else (a map, a cable, a coach's board)? Draw it: add a scene to SCN or ART in scenes.js, original drawing only.

- thumbnail: `thumb` = {kicker, title (≤ 4 words), sub, size, player + pose + s + y | art}. The words must make one curious, not repeat
  the video title, and be true.

### Quality gates — do not send an episode that misses one
1. `prev` prints VARIETY: pictures ≥ 75 %, no kind three times in a row, no two plain text cards in a row, no OVERFLOW.
2. The picture shows what the sentence says (shot when he shoots, the ladder when the packet is dropped). No filler art twice in a row.
3. First 15 s: the strongest moment or the real problem, a moving scene, and the question the video answers. No greeting.
4. Every chapter ends with an open question or a turn; every 60–90 s something new (new scene kind, number, twist).
5. nba: at least 2 big moments told as a scene (score, clock, who guards him) and one comparison with `bars`. Tell a story with cause
   and effect, not a list of awards. packet: predict → run → explain; at least 3 `seq`/`topo` with moving packets, one real failure.
6. Script read twice as a viewer: cut every sentence that adds nothing ("he was a big star"). Facts still need two sources.
7. Watch the finished video: one frame every 10 s as contact sheets (not 12 frames), LOOK at all of them, transcribe 3 random minutes,
   check that speech is clear over the music. Write what you fixed in review.md.
8. One very good episode beats two average ones. If time is short, finish one channel and say so.

### Hand-over so it can be uploaded without Kutay
**EVERY run (the every-2-days one too) MUST push the files to `upload-tmp`; files only sent in a chat cannot be scheduled.**
**RESCUE FIRST:** while RESERVE.md has a line "files sent to Kutay directly; not on upload-tmp", the next run
re-renders those from their script.json (tts → qa → film → thumb, no rewriting), pushes them to upload-tmp and fixes the line. Only
then make new episodes, if time is left.
If video.mp4 is over 95 MB make a copy: `ffmpeg -i video.mp4 -c:v libx264 -crf 21 -preset fast -maxrate 1350k -bufsize 5M -c:a copy
-movflags +faststart small.mp4` (lower maxrate for videos over 8.5 min) and use that copy.
Besides SendUserFile, push video.mp4 (< 95 MB) + thumbnail.jpg to the separate branch `upload-tmp` as `<channel>-<slug>.mp4/.jpg`
(never to main), and write that name in longform/RESERVE.md. The Studio session schedules it.

## Engine basics (longform/engine)
- `script.json` per episode → `python3 longform/engine/build.py <ep> tts|qa|prev|frames|asm|thumb`.
  Cards: title, chapter, big, stats, bullets, term, topo, compare, timeline, player (see page.html).
  `prev <ids>` writes p###.jpg stills and prints OVERFLOW — fix every overflow before frames.
- English voice: Kokoro "packet" blend (fast). Turkish: Chatterbox via tts_tr_worker.py (slow, ~1 min per sentence
  on 2 CPUs; restarts every 20 clips) + `qa` (faster-whisper) → re-voice clips with similarity < 0.9 by writing
  {"idx": seed} into redo.json and running `tts` again. Turkish text: tr_norm.py (names via sozluk + extra dict,
  numbers to words). Write suffixed numbers in words in `say` ("iki bin dokuzda"); plain numbers/years are converted.
- Setup on a fresh machine: `apt-get install -y iproute2 iputils-ping tcpdump dnsmasq iptables conntrack
  isc-dhcp-client dnsutils curl frr`, `pip install --break-system-packages playwright kokoro-onnx soundfile librosa
  faster-whisper chatterbox-tts==0.1.7`, google-chrome must exist (else `playwright install chromium` and change
  executable_path), Kokoro models via pipeline/setup.sh.
- Videos are NOT committed (size). Commit script.json, lab scripts, outputs (out/), chapters.txt, upload.txt.

## Packet Secrets lab rules
- `term` `out`: give WHOLE lines (no chunking in make_script.py). The engine wraps at spaces, indents continuation rows and keeps
  highlighted phrases together (2027-01-01); `prev` flags any mid-word wrap. `nowrap: true` on a card keeps lines whole.
- Every terminal output on screen comes from a lab script in longform/packet/labs/ run in Linux network
  namespaces (never typed by hand, never edited; long lines may be wrapped). The command shown must be the command
  that produced the output. Use documentation IP ranges (192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24) for
  "internet" addresses. Keep namespace DNS inside /etc/netns/<ns>/ (the script does it).
- Structure: hook → topology → build step by step (show the problem before the fix) → explain the output →
  "what a network engineer checks" → recap → question for comments → subscribe. 1,000–1,300 words.
- Practical framing (home / phone / office). Next topics: longform/packet/topics.json.

## nba1o1 Efsaneler rules
- 8–10 min career documentary in natural Turkish. Every number/date verified by two independent sources
  (list them in script.json "sources"); drop anything single-sourced. No logos, photos or footage: player card
  (back view, team colours), stats, timeline, compare cards. Avoid politics and private life.
- Structure: hook → 5–7 chapters → legacy → a specific question for comments → subscribe. 1,050–1,300 words
  (the voice runs ~170 words/min after pacing, so this gives 7–9 min).
- Pacing (Kutay found the first video too pausy): every nba script.json must contain
  "squeeze": 0.16, "tempo": 1.06, "gap": [0.04, 0.12]. After asm, check gaps > 0.4 s are < 40.
- QA: whisper misspells foreign names (Sacramento→Sakramento etc.); only re-voice clips where words are missing,
  wrong or garbled, not spelling-only differences. If a seed fails twice, rephrase the sentence.
- Thumbnail claims must be true on their own (e.g. not "İLK TÜRK NBA FİNALİ": Mehmet Okur played the 2004 Finals).
- Next topics: longform/nba/topics.json.

## Upload text (upload.txt per episode)
Title (≤ 70 chars, keyword first) · description (2–3 lines, then chapters from chapters.txt, then sources for nba,
"Seslendirme yapay zekâ ile üretildi." / "Narration is AI-generated." line) · 10–12 tags · category (28 / 17) ·
"Altered or synthetic content: yes" (voice). Packet descriptions mention: "All terminal output is from a real lab."
