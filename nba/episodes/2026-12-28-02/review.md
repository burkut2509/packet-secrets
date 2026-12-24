# Review — 2026-12-28-02 (nba daily run 2026-12-24, target day 2026-12-25)
- Preview: compare hook 2-3-2 vs 2-2-1-1-1 both cards on by 0.5 s; 32.1 s.
- Watch 1 (final 32.1 s; check_audio): WER 0.07 pass, but "sekiz güne kadar" heard as "8 bine kadar". Fix: "bazen sekiz gün evinden uzak kalıyordu".
- Watch 2 (final 33.5 s; frames 0.3/1/4/7/10/13/16/19/22/25.5/28.5/32.5): WER 0.05 pass. Found: Auerbach stat row 3 ("2 şehir değişikliği") stayed a ghost row (never spoken). Fix: delays [0, .3, .6] on that stat.
- Watch 3 (re-render 33.5 s; frame 16.3 + check_audio): all 3 rows lit, WER 0.05 pass. Recap end card OK.
- Facts: 2-3-2 from 1985 for travel/media (SI, ESPN); Auerbach raised travel in 1984 (ESPN); "as many as eight days away from home" (Stern, ESPN; SI paraphrase); unanimous vote Oct 2013, 2-2-1-1-1 from 2014 Finals (ESPN, SI, Dallas News); "back to 2-2-1-1-1" (Fox News). 1985-2013 = 29 Finals (arithmetic; ESPN "nearly 30 years"). 2 vs 4 city changes in 7 games = arithmetic of the formats.
