# Review — 2026-12-15-03 (daily run 2026-12-14) — reserve (Buffer allows 2 posts/day)

## Preview
- Layout clean, no changes.

## Watch 1 (final render + check_audio)
- WER 0.24 (FAIL) only from caption spelling: voice said "onuncu", "playoff" correctly, ASR writes "10.", "play-off".
  Set `show` in ASR spelling (digits, "play-off") -> re-rendered.
## Watch 2
- WER 0.02 (pass). Hook at 0.6 s "10. SIRA" matches title. Cards readable; CTA clean; 36.3 s. Nothing to fix.

## Facts (two sources each)
- Seeds 7-10, 7v8 winner = 7 seed, 9v10 loser out, last game for 8 seed: NBA.com (Jul 2022) + Wikipedia.
- Format from 2020-21, permanent in 2022: NBA.com + Wikipedia.
