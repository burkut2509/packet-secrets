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
