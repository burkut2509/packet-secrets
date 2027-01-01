# Daily run — nba1o1 (3 Turkish Shorts per day)

1. `bash pipeline/setup.sh && bash nba/setup_voice.sh`
2. Read `nba/topics.json`; take the next 3 backlog topics with 3 different formats.
3. VERIFY every fact with web search first (rulebook, NBA.com, Basketball-Reference). Drop anything you cannot confirm. Note the sources in the spec as `"sources": [...]` (not shown on screen).
4. Write `nba/episodes/<date>-0N/spec.json` per `nba/SPEC.md`: 25-45 s, hook first, `cta` last ("Basketbolu öğrenmek için abone ol."). Use `court` scenes for rules, `stat` scenes for players. Natural Turkish.
5. `python3 nba/render.py --preview ...`, LOOK at preview.png, fix overlaps, render (the Turkish voice is slow on CPU: ~4-5 min per Short).
   Then `python3 nba/check_audio.py nba/episodes/<id>`: it must exit 0 (WER ≤ 0.15). If not, rephrase the badly pronounced sentence and render again (max 2 retries; otherwise skip that Short and report).
6. Move topics to `done`, commit, push, check raw URLs return 200.
7. Buffer channel "nba1o1": metadata.youtube `{type: short, title (Turkish, ≤ 60 chars), categoryId: "17", madeForKids: false, privacy: public}`; description in Turkish with 3-5 hashtags incl. #nba #basketbol #shorts.

**Posting times and titles: follow /POSTING.md (it overrides any fixed times written here).**
**Quality: follow /QUALITY.md before scheduling.**

**Length (updated by daily review 2026-12-15, Buffer views 12-09..12-14):** the earlier "long Shorts do worse" finding did
not hold once views matured: 82 maç (40 s) reached 1,281 and Hedo (38 s) 1,265, and the average is about the same for
<= 36 s (1,043, n=7) and > 36 s (1,008, n=5). Keep 28-36 s as the normal target because it keeps the script tight, but do not
drop a needed fact to get there; up to 40 s is fine. One idea, 4-6 scenes. Judge a Short's views only after ~3 days.
**Text-only scenes (daily review 2026-12-14):** 12-15-03 (play-in) used 3 `title` scenes out of 5 — three big-text
frames in a row read like a slideshow. Max 2 `title` scenes per Short; show brackets, seeds and rules with `court`,
`compare` or `stat` visuals instead. Length check: all three 12-15 Shorts landed at 34.7-36.3 s — keep it there.
**Muted viewers (daily review 2026-12-15):** check the caption chunks of every rule sentence. If a chunk alone says the
opposite of the rule (12-16-01: "GENELDE HÜCUM FAULÜ" before "alamaz"), rewrite the sentence positively, e.g.
"genelde savunma faulü çalınır".

**Formats and closing question (Kutay, 2026-12-15 weekly review):** views are steady (~950/Short) but engagement is
low (0.44%). (1) Weight the formats toward Oyuncu stories and "Neden?" (best: 82 maç 1,281, Hedo 1,265, LeBron 1,233):
of every 3 Shorts at least 2 are Oyuncu or Neden?; Kural at most 1. (2) Every Short ends with a short question to the
viewer, spoken and on screen, in the last scene before the cta, e.g. "Sence en iyi pivot kim? Yorumlara yaz." —
a different, specific question each time (an opinion or a guess, never yes/no). Put the same question at the top of
the description.

**End card (night studio 2026-12-16):** set `cta.layout` in every spec; the 3 Shorts of a day use 3 different layouts (classic /
side / teaser / recap, see pipeline/SPEC.md). If the renderer prints "WARNING: end card", change the layout and re-render.
Use `teaser` only for a topic that is already made or next in the backlog, and never promise a date.

**Length with the closing question (daily review 2026-12-16):** the 12-17 Shorts follow the format and closing-question rules,
but grew to 39.2 / 40.5 / 41.8 s. Plan the question inside the 40 s limit: drop one secondary fact, not the question.
**Old games (daily review 2026-12-16):** for anything before 1979-80 do not show the modern `court` with its three-point line
(12-17-03 did, for a 1951 game); use `stat`, `compare` or `balls` until the court has a period option.
**Opening scene (daily review 2026-12-17):** 12-18-01 and 12-18-03 both open on the same `player` layout (back of a jersey, big number title).
At most one Short per day opens on `player`; open the others on `hoop`, `balls`, `court`, `stat` or `compare`. The `hoop` opening of
12-18-02 (question + the measured height on screen at 0.3 s) is the model. Length is back on target (37.3-40.1 s): keep it.
**Closing question (daily review 2026-12-18, Buffer):** the question rule has brought 0 comments on every post since 12-15, and the
"SIRA SENDE" scene is the same empty text frame in all six 12-19/12-20 Shorts. Keep the question but make it easy to answer: give 2-3
named options on screen ("Kobe mi, Luka mı, Wemby mi?"), keep the scene <= 3.5 s, and pin the same options in the first line of
the description. Facts: the 12-18 Kobe Short's "Adebayo 83 (2026)" line was re-checked and is correct.
**Repeats across days (daily review 2026-12-19):** the Kobe 81 Short (posted 12-18, question "83 sayıyı ilk kim geçer?") and the
Adebayo 83 Short (12-20, "Sıradaki 80 sayıyı kim atar?") show the same 100 / 83 / 81 ranking and almost the same question two days
apart. The same player, record or ranking may lead a Short at most once in 7 days (check the last 9 specs and Buffer), and the
closing question must not repeat the idea of any question from the last 9 Shorts. The 12-21 Shorts named 2-3 options in the
question (good): keep that.
**Same-type repeats and 2-row stats (daily review 2026-12-20):** 12-21-02 (Lakers adı) and 12-22-03 (Knicks adı) are both team-name
origin stories made one day apart: a sub-format like "takım adı nereden geliyor" at most once in 7 days. A `stat` scene with only 2
rows leaves the lower half of the band empty (12-22-01, ~11 s): use 3 rows, or show 2 numbers as a `compare`.
**Question cards (night studio 2026-12-23):** write the closing question as a `question` scene (nba/SPEC.md): `ask` + 2-3 `options` as they should be read on screen. It replaces the empty "SIRA SENDE" text frame; do not show the options on a `list` or `compare` any more.
**Phonetic spelling on screen (daily review 2026-12-23):** captions come from `show`, else `say`. 12-26-01's cta `say` "Her gün bir En
Bi Ey hikâyesi..." had no `show`, so the caption reads "EN Bİ EY HİKÂYESİ". Every scene whose `say` uses a phonetic spelling (En Bi Ey,
Vilt Çembırleyn, Yokiç, Tandır, Nagıts...) needs a `show` with the real spelling, the cta included; grep the specs before rendering
and LOOK at the cta caption frame.
**Same visuals across days (daily review 2026-12-23):** the `hoop` 3,05 m drawing is in 3 of the 6 newest Shorts (12-26-02, 12-27-01,
12-27-03 as hook) and the `balls`-on-parquet picture in 4 (12-26-01, 12-26-03 as hook, 12-27-02, 12-27-03); 12-26-01 and 12-27-02
both end on the "AKLINDA KALSIN" recap. Use `hoop` only when a height is the point, and each of `hoop`, `balls` and the recap end
card at most once per day; the opening scene type must differ from the previous 3 Shorts' openings.
**Never repeat a posted topic (daily review 2026-12-24):** the night studio's 12-29-02 "Basketbol Topu Neden Turuncu?" is the same Short
as 12-17-01, posted 12-17 (same facts, same three answer options), because nba/topics.json held the topic twice. Before writing a spec,
grep the titles and topics of ALL earlier nba specs (`grep -h '"title"' nba/episodes/*/spec.json`) and `done` in nba/topics.json for the
topic's key words (player, record, rule, object); a match means pick another topic. This applies to extra days and reserve drafts too.
**Duplicate check tool (night studio 2026-12-25):** before writing a spec run `python3 nba/check_dupes.py --text "<topic key words>"`;
`nba/render.py` also prints "WARNING: possible duplicate topic, shares X, Y with ..." before the voice step (2+ shared key words with
any earlier nba spec title or `done` entry). A warning means: open that spec and decide; same player/record within 7 days or the same
facts = pick another topic. It flags the same player too (Kobe 81 vs Adebayo 83, Curry twice), which is what the 7-day rule needs.
**Same middle every day (daily review 2026-12-24):** 5 of the 6 newest Shorts (12-28-01/02/03, 12-29-01/02) use `list` + a two-card
`compare` + `stat` before the question; 12-28-01 and 12-28-02 are almost the same sequence (list/compare/stat/compare vs
compare/list/stat/compare). Per day: `compare` in at most 2 Shorts, `list` in at most 2, and no two Shorts of the day share 3 of their
first 4 scene types. Use `court`, `player`, `hoop`/`balls` (once a day, see above) or a single big `stat` to vary the middle.
**Hook picture = the subject (daily review 2026-12-25):** 12-31-03 asks "Kim bu? NBA logosundaki oyuncu" over the generic `balls`
picture (one ball on brick), and 12-30-02 opens the All-Star Short on three balls: two of the three newest openings use `balls` as a
filler. The first frame must show what the hook is about (the person as a `player` jersey with "?" for a "kim bu?" hook, the score as
`stat`/`compare` for a game, the court for a rule). Use `balls` only when the ball itself is the topic. Facts of 12-30/12-31 checked: correct.
**Comments (daily review 2026-12-28, Buffer 12-21..12-27):** views steady (667-907 per post once mature) but still 0 comments on every
post and engagement 0.22-0.45%, with options named in the question and the description. Keep the question cards; make the ask a real
disagreement with a reason ("Hangisi daha büyük hata: Hawks 2018 mi, Dallas 2025 mi?" in 2027-01-03-01 is the model) rather than a
"best ever" poll (en iyi pivot / üçlükçü / oyun kurucu were 3 of the last 7). Re-check when the card Shorts (rendered from 12-27) have posted.
**No count-up on the hook (daily review 2026-12-29):** 2027-01-05-02 opens on "18 evet oyu / 2 hayır oyu" at 0.3 s while the real vote was
56-13: the `stat` count-up shows wrong numbers on the frame a swiping viewer judges. Until nba/render.py changes the default
(/IMPROVEMENTS.md PRIORITY 2), set `"count": false` on every row of scene 1 and on every value > 99, and check the 0.3 s frame (not only 0.8 s).
**Static hook stat (daily review 2027-01-01):** 2027-01-01-03 opens on the full 3-row `stat` "17 blok / 12 sayı / 16 ribaund" and holds that
exact picture ~0-11 s while the voice moves on to the 1973 record. A hook `stat` lasts <= 5 s; cut to the next visual (`title` year, `court`,
`list`) on the words that change the subject. Keep English names in captions in their own spelling (no "WİLT", "CHAMBERLAİN"): write them
in `show` as the renderer prints them until the keep-case item in /IMPROVEMENTS.md is done.
