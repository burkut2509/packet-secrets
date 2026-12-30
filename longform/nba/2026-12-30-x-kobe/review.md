# Review — 2026-12-30-x-kobe (extra reserve run, engine v2)
- Facts: every number/date checked against two independent sources (script.json "sources"). Found while checking: Bam Adebayo scored 83 on 10 Mar 2026 (NBA.com/WTOP list + NPR, CBS, Al Jazeera), so Kobe's 81 is now third — the script says it stayed second for 20 years. Dropped single-sourced items (high-school point total 2,833 vs 2,883 conflict, 2004-05 34-48 record, 2010 Game 7 rebounds, "down 10" in the final game).
- Pacing keys squeeze 0.16 / tempo 1.06 / gap [0.04, 0.12]; 1,062 words; 7:05; gaps > 0.4 s in voice: 24 (< 40).
- prev: OVERFLOW none; VARIETY 99 % pictures. Halftime clock card showed a meaningless "0,0" → changed to a duel card before film.
- TTS: worker OOM-killed once when the Packet render started (Chatterbox ~5 GB) → renders and TTS run one at a time.
- QA round 1: 26 flagged; re-voiced 15 with missing/garbled words (5, 8, 20 had a hallucinated tail, 24, 29, 30, 37, 46, 49, 51, 52, 59, 73, 84, 93); spelling-only name diffs left. Round 2: 6 still off → rephrased 8, 24, 30, 37, 59, 73 and re-voiced. 30 still reads "Şakir" for Şakil O'Nil in whisper (name spelling only), accepted.
- Watch 1 (final render): contact sheets of one frame every 10 s (5 s … 425 s) — figures match narration (81-point shot vs TOR, 4 airballs miss, 6/24 vs BOS, 97-96 board in the farewell), no cut-off text, CTA says abone ol.
- Transcript 1:10–2:10, 3:20–4:20, 5:30–6:30: clear over the music; found "2009 ve 2009" repeated in clip 85 and "46'un" (şut swallowed) in clip 50 → rephrased + re-voiced both, re-rendered cards 50 and 85, checked frames at 3:34 and 6:06.
- Thumbnail: "18 GERİDE / 81 SAYI / TEK GECEDE" — true on its own (trailed by 18 in the 3rd quarter, 81 points that night).
