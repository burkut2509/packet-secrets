# Review — 2026-12-09-03 (Wilt Chamberlain 100 sayı, format: Rekor / hikâye)

## Preview
- "169-147" card value overflowed into its label → moved the score into the subtitle, card shows attendance 4.124 instead; "50.4" → Turkish "50,4".

## Render 1 — check_audio WER 0.20 (fail)
- "NBA'in" heard as "Bayern", "Wilt'in" as "Wilton", "NBA" in CTA as "anba"; spoken numbers counted as digit mismatches.
- Fix: phonetic "En bi ey" with real spelling in `show`; ending → "rekor hâlâ Chamberlain'de"; numbers 83 and 50,4 kept on screen only.

## Watch 1 (render 2, WER 0.14 — pass)
- Hook "100 SAYI" visible at 0.3 s, "ama tek bir video yok" by ~1 s; cards readable, no overflow; 36.5 s; ending "rekor hâlâ Chamberlain'de" lands.
- Audio: "Bam Adebayo" transcribed as "Bama Debye" (fast, but recognisable); accepted.
- "TV YOK" scene is a static title for 6.5 s → replaced with a YOK / VAR comparison (TV yayını, video kaydı vs fotoğraflar, son çeyreğin radyo kaydı) so the screen matches the narration.

## Watch 2/3 (final render, WER 0.13 — pass)
- YOK / VAR comparison appears with "televizyonda yayınlanmadı … radyo kaydı"; "Bam Adebayo" now transcribed correctly; "Wilt" heard as "Will" (minor). 35.7 s; hook at 0.3 s; CTA clean.
- Done — no further changes.
