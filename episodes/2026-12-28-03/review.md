# Review 2026-12-28-03 "New Router? Keep Your Wi-Fi Name and Password" (35.0 s)
Sequence: chain, journey, compare, terminal (lab as the payoff, scene 4), cta(side). Format: "Myth vs Fact" style (what breaks vs what rejoins).
Lab (real): psk.py (this folder) = WPA2-Personal PSK, PBKDF2-HMAC-SHA1(password, salt=SSID, 4096, 32 bytes); checked against the 802.11i test vector
(password/IEEE -> f42c6fc5...). `psk.py HomeWiFi sun42` -> 79ef9ed4abf236f1..., `psk.py HomeWifi sun42` -> 8d203e2f3b333c6b...
- Preview 1: the psk commands wrapped (long password) -> shorter password sun42, size 50.
- Watch 1 (final; 12 frames + faster-whisper): hook visual at 0.3 s; journey stops light on their words; compare cards on time; keys on their words; side end card.
  Problem: "HomeWiFi vs Homewifi" differs in TWO letters while the voice says "one letter" -> changed to HomeWiFi vs HomeWifi everywhere, keys recomputed, re-rendered.
- Watch 2 (frames 15 s, 31 s, end): compare shows "HomeWiFi vs HomeWifi", terminal shows the new keys; captions are upper-case (HOMEWIFI) so the case difference is
  carried by the card and the terminal. Done.
Facts: phones match a saved network on SSID (case-sensitive, exact bytes) and security type; WPA3-only (SAE) cannot be joined by WPA2-only devices; WPA2/WPA3 transition mode accepts both.
