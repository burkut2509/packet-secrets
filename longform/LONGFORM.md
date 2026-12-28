# Long-form videos (16:9, 8–12 min) — Packet Secrets labs + nba1o1 "Efsaneler"

Schedule (Kutay, 2026-12-28): one long video per channel every 2 days, both channels on the same days:
Mon 28 Dec, Wed 30, Fri 1 Jan, Sun 3, Tue 5, … (days since 2026-12-28 is even).
Upload: NOT via Buffer. When both are finished, send Kutay the files (video, thumbnail, a text file with title,
description, chapters, tags) and a short note; he uploads them together with Claude in YouTube Studio.

Extra night run (Kutay, 2026-12-29): every night at 05:17 Istanbul an extra episode per channel is made for the
reserve (longform/RESERVE.md), max 4 unuploaded reserve episodes per channel. Two tasks share the topic lists, so:
CLAIM a topic first — move it from "next" to "claimed" with date + task name in topics.json, commit and push
immediately (pull --rebase and pick another topic if the push races). Never take a claimed topic.

Long jobs: a background process is killed a few minutes after the reply ends. Run tts/frames in the background
but keep the turn alive (poll with sleep loops ≤ 9 min per call) until everything is finished and sent.

## Engine (longform/engine)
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
