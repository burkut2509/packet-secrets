# Review 2026-12-29-01 "Phone Location Without GPS? Your Wi-Fi Did It" (38.2 s)
Sequence: title, journey, compare, chain, title(_nomap tip), cta(recap). Format: "What happens when" (what your phone sends). No terminal: a Wi-Fi scan / location lookup cannot be run honestly in the lab.
- Preview 1: nothing cut off or overlapping; journey stops readable at t=0; compare 2nd card on its words.
- Watch 1 (final; frames 0.3/1.0/3.8/7.6/11.5/15.3/19.1/22.9/26.8/30.6/34.4/37.8 + faster-whisper base.en): hook visual (phone + "No GPS. Still found.") at 0.3 s;
  journey packet "router IDs" out, "you're here" back while the voice says it; Wi-Fi card on "With Wi-Fi", towers card on "cell towers"; chain packet "ID + GPS" on "report";
  _nomap card short (~4 s); recap end card with SUBSCRIBE. Transcript matches the script (whisper heard "End the" as "in the"). No changes needed.
- Watch 2/3: not needed.
Facts: phones scan nearby APs (BSSID + RSSI) incl. networks never joined and query Apple/Google location services; the AP database is crowd-sourced from GPS-equipped phones.
Wi-Fi positioning is typically tens of meters, cell-ID hundreds of meters to km. SSID suffix _nomap: Google (support.google.com/maps/answer/1725632) and Apple (since 2024) leave the AP out.
