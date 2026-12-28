# nba1o1 — episode spec (`nba/episodes/<id>/spec.json`)

Same format as `pipeline/SPEC.md` (Packet Secrets), with these differences:
- `"lang": "tr"` — Turkish narrator: Chatterbox Multilingual (MIT) with our own reference clip `nba/voice_ref_tr.wav`, installed by `nba/setup_voice.sh`. Do NOT use the Piper tr_TR-dfki voice (CC-BY-NC-SA, no commercial use). Write `say` in natural spoken Turkish; write numbers as words ("üç", "yirmi dört").
- Theme: warm dark background, orange accents, mascot "Topik" (a basketball with eyes). End card says "ABONE OL" + @nba1o1tr.
- End card `cta.layout`: classic | side (`bubble`) | teaser (`next`) | recap (`recap`), same rules as in `pipeline/SPEC.md`: 3 different layouts per day, text in Turkish (e.g. the closing question as `bubble`).
- `youtube.categoryId`: "17" (Sports).
- Extra scene types:
  - `court`: half-court seen from above (hoop at top). `highlight`: paint | three; `players`: [{x, y (0-1), team: a|b, label, ball, to:[x,y], at, travel}]; `arrows`: [{from:[x,y], to:[x,y], at, color}]; `timer`: {from, to, span} shot clock; `ra`: true | "flash" draws the restricted-area arc; `label`: text under the court.
  - `player`: `name` (big text above), `surname`, `number`, `skin` (light|medium|dark, match the real player), `team`: {abbr, c1:[r,g,b], c2:[r,g,b]} (team colours), `sub` (orange line under the figure).
  - `stat`: `name`, `sub`, `items`: up to 4 × {value, unit, label, color, count:false for years}.
  - `balls`: 1-3 bouncing basketballs on parquet: `balls`: [{kind: brown|orange|tricolor, label, at}], `big` (text above), `label` (text below).
  - `hoop`: hoop seen from the front with a height ruler in metres. `kind`: basket (1891 peach basket on a balcony rail) | rim; `ft` (default 10), `raise`: {at, to} (feet), `shot`: in | miss, `person`: false hides the figure, `label`, `ruler`: false hides the ruler, `fans`: true (basket only) spectators on the balcony, one swatting at the ball.
  - `question` (closing question, night studio 2026-12-23): `chip` ("SIRA SENDE"), `ask` (the question, short; default: first sentence of `show`), `options`: 2-3 × (text | {label, note, color}) written in the case they should appear ("LeBron", "4'e 4"). Draws 2-3 full-width A/B/C answer cards + a pulsing "YORUMLARA YAZ" line; the card whose name is being spoken lights up. Keep the voice <= 3.5 s. An older `title` scene whose `big` is "A? B? C?" is drawn the same way automatically.
- Extra `compare` icons: `box` (wooden crate), `basket` (peach basket).

## Content rules (important)
- Turkish language, correct spelling and diacritics (ç, ğ, ı, İ, ö, ş, ü).
- Every fact, number and date must be verified with a web search that same day (official NBA rulebook / NBA.com / Basketball-Reference). Prefer career/season totals that are stable; say the season when quoting a season stat. If unsure, leave it out.
- No NBA/team logos, no player photos, no game footage, no copies of real uniform designs. Team colours ARE allowed (Kutay approved 2026-12-09) on our own original drawings: `team_badge()` badges and `player_back()` figures. Names and stats as facts are fine. Never imply this is an official NBA channel.
- Formats to rotate: "Kural" (a rule explained on the court), "Oyuncu" (one player's story + 3-4 stats), "Neden?" (why something in basketball is the way it is), "Rekor" (a record and its context).

## Player figures (helper `player_back()` in render.py, approved look 2026-12-09)
- Skin tone must match the real player: `skin="light" | "medium" | "dark"` (Kutay's request). Back view only, surname + number, no likeness.
- Team badges (`team_badge()`): approved by Kutay 2026-12-09 (see nba/samples/badges_players.png) and may be used in episodes, in team colours with the team abbreviation.
