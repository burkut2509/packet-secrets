# Review — 2026-12-09-02 (Stephen Curry, format: Oyuncu / sayılarla)

## Render 1 — check_audio WER 0.20 (fail)
- "Stephen Curry" pronounced like "Stephane Jari", "MVP" → "Mevi P", "NBA" → "emba".
- Fix: phonetic `say` ("Stefın Köri", "em vi pi"), on-screen captions keep the real spelling via `show`; CTA uses "basketbol" instead of "NBA".

## Render 2 — WER 0.21 (fail, but audio now correct)
- ASR now hears "Stephen Curry", "MVP", "Ray Allen" correctly; remaining mismatch = phonetic `say` vs real spelling + numbers as digits.
- Fix: "em vi pi" → natural Turkish "en değerli oyuncu" (caption keeps "MVP"); second "Köri" → "O".

## Render 3 — WER 0.16 (fail by one word; audio fully correct)
- ASR: "Stephen Curry", "en değerli oyuncu", "Ray Allen" all clean. Remaining diffs: 402/4000 as digits, "hikâye" vs "hikaye", "Allen'ın" vs "Allen'in".
- Fix: `say` uses "hikayesi" and "Allen'in" (caption keeps "Allen'ın").

## Watch 1 (render 3 frames)
- Hook "402 ÜÇLÜK" at 0.3 s, "tek sezonda" by 1 s; shot arrow animates; cards count up cleanly; 28.3 s.
- Caption "Curry," while the voice says "O," → caption now follows the voice. "(en değerli oyuncu)" caption split awkwardly → caption = voice text; the stats card already shows "MVP oyu: oy birliği".

## Watch 2/3 (final render, WER 0.13 — pass)
- Audio: every word correct (Stephen Curry, en değerli oyuncu, Ray Allen, 402, 4000). Captions now follow the voice; hook at 0.3 s; 28.6 s; CTA clean.
- Done — no further changes.
