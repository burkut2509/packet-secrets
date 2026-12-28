# 2026-12-31-01 Wi-Fi Signal Strength in dBm: Why It's Negative (41.6 s) — SCHEDULED 12-31 W2
Preview: compare heads were uppercased to "-3 DB"/"-10 DB" (wrong unit case) -> heads HALF / A TENTH, "-3 dB"/"-10 dB" as lines.
Watch 1 (final render; frames 0.4 s + every 4.2 s to 37.4 s, faster-whisper base.en): hook terminal readable at 0.4 s, transcript matches script, no cut-off/overlap, end card SUBSCRIBE. Nothing to fix.
Watch 2/3: not needed (no change after Watch 1). Lab output is real (dbm.py: 10**(dBm/10)).
Facts: 0 dBm = 1 mW; +20 dBm = 100 mW; -67 dBm = 2e-7 mW; 100 mW / 2e-7 mW = 5e8; 3 dB ~ half, 10 dB = tenth; -67 dBm common design target for voice/video.
