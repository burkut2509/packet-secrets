# Review 2026-12-29-03 "WPS Button on Your Router: Why I Turn It Off" (37.9 s)
Sequence: chain, flow (2 nodes, ~4.6 s voice), terminal (lab at scene 3), list, cta(classic). Format: "Myth vs fact" (the convenient button that leaks the password). The day's one threat topic.
Lab (real): bash `echo $((10**7))` -> 10000000, `echo $((10**4 + 10**3))` -> 11000.
- Preview 1: `python3 -c 'print(...)'` commands wrapped into 2-3 rows -> bash arithmetic, one line each.
- Watch 1 (frames 0.3/1.0/3.7/.../36.5 + faster-whisper): hook said "Press it" without naming the button -> "Press your router's WPS button, and devices join without the password.",
  the "two minutes" moved to the chain note "2-minute window". Everything else fine: "1st half OK" on "each half", 10000000 on "ten million", 11000 on "eleven thousand", list rows on their words.
- Watch 2 (re-render 37.9 s; frames 0.3/1.0/3.8 + transcript): hook names the WPS button at 0-5.2 s, chain note readable, rest unchanged. Done.
Facts: WPS push button opens a ~2-minute window; 8-digit PIN with a checksum digit, verified in halves (4 + 3) -> 10^4 + 10^3 = 11,000 tries (Viehböck, Dec 2011; Reaver: hours).
Many newer routers rate-limit/lock out; iOS never supported WPS; Android 9 removed it.
