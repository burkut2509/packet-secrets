# nba1o1 weekly review (Kutay's own analysis)

Source: Kutay writes each week's team/player/fantasy analysis in the Claude doc
"nba1o1 Haftalık Analiz" (https://claude.ai/artifact/3FA1VDb6hSZaaDHY9wX7rt), newest week on top, heading
"## Hafta: GG.AA.YYYY". A week is ready when its heading contains [HAZIR] and not [İŞLENDİ].

Kutay groups the week by day: "#### Pazartesi, 14.12 (4 maç)", "#### Salı, 15.12" … Under each day he writes one
bullet per team; two consecutive bullets about teams that played each other are one game (e.g. Orlando bullet +
Philadelphia bullet = ORL–PHI). The "Takımlar" and "Oyuncular" lists are only his index of who he covered. Keep the
day order in the video and blog (day → game). A day heading with nothing under it is skipped.
Kutay works game by game: a week is usually a set of notes per game (e.g. "Orlando – Philadelphia: ...", with
team, player and fantasy remarks mixed in the same note), not separate team/player/fantasy sections. Accept any
layout. Treat each game note as one unit: it becomes one chapter of the video and one section of the blog, in his
order. Pull the players he names and the fantasy picks he lists out of the note (fantasy picks go in a closing
"Fantasy takip listesi" part); don't move his opinions between games or merge games.

1. Use Kutay's text as the backbone: keep his opinions and judgements; only tighten wording into natural spoken
   Turkish, fix obvious typos, and verify every number/date with two sources (if a number he wrote is wrong, use the
   correct one and note it in review.md). Never add opinions he didn't write.
2. Format by length of his text: ≤ ~180 words of substance → one Short (≤ 60 s, 9:16); longer → a regular video
   (16:9, 1920x1080, one chapter per game note). If the nba renderer lacks 16:9 support, add it (W/H from spec),
   test-render, then use it.
3. Visuals: NO real logos, NBA marks, player photos or footage. Teams = team colours + city abbreviation text (LAL,
   BOS…). Players = original back-view silhouette in team colours with surname + number on the jersey. Stats as
   charts/tables, court diagrams for plays. (Logo-like team badges only after Kutay approves a sample.)
4. Voice: the Chatterbox Turkish voice (until Kutay's own voice replaces it). Run nba/check_audio.py.
5. Full QUALITY.md loop (3 watches). Files go to nba/weekly/<week date>/ (spec, video, review.md).
6. Blog: write blog.md in the same folder — his analysis as a readable Turkish article, one heading per game, with a stats
   table (same facts, no new opinions). Not published anywhere yet.
7. Schedule in Buffer on the nba1o1 channel (see the cap rule in POSTING.md: on that day only 2 daily Shorts — if 3
   are already scheduled for that day, move the latest of them to the reserve drafts), Monday 22:00 Türkiye time (20:00 Belgrade; if that is past, the next
   day same time). Title per POSTING.md, e.g. "NBA Haftalık: …" with the week's biggest story. Short → type short;
   video → type video; categoryId 17.
8. Mark the week in the doc heading as [İŞLENDİ] and report to Kutay in Turkish.
