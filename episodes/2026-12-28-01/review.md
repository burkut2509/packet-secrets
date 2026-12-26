# Review 2026-12-28-01 "Hotspot Slow on Your Laptop? Here's Why" (37.4 s)
Sequence: title, compare, terminal (lab in the middle, scene 3), list, cta(classic). Format: "What happens when" (one extra stop).
Lab (real): three Linux network namespaces (tower, phone with ip_forward=1, laptop on 172.20.10.0/28, the iPhone hotspot range); from the tower
`ping -c1 phone | grep -o ttl=..` -> ttl=64, `ping -c1 laptop | grep -o ttl=..` -> ttl=63 (the phone forwards the laptop's replies: one hop more).
- Preview 1: right compare card overflowed (4th line below the card) and the full ping lines wrapped into 3 rows -> 3 short lines per card, grep -o for the TTL, size 42.
- Watch 1 (final; frames 0.3/1.0/3.7/7.5/11.2/15.0/18.7/22.5/26.2/30.0/33.7/36.6 + faster-whisper): hook visual at 0.3 s; laptop card on "Your laptop goes over Wi-Fi";
  TTL lines appear on their words; list rows on their words; classic end card with SUBSCRIBE. Transcript matches the script word for word. No changes needed.
- Watch 2/3: not needed.
Facts: the laptop's traffic is NATed and forwarded by the phone (TTL -1 per hop; carriers can use the lower TTL to spot tethering). iPhone 12+ hotspot uses 5 GHz
unless Maximize Compatibility is on (then 2.4 GHz). Many plans give hotspot a separate allowance or speed cap. USB tethering removes the Wi-Fi hop.
