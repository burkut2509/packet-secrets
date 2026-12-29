# 2027-01-01-01 Wi-Fi Extender Slow? Why It Can Halve Your Speed (32.6 s) — SCHEDULED 01-01 W2
Preview: nothing overlapping or cut off (journey notes, chain note wraps to 2 lines inside the band).
Watch 1 (final render; frames 0.4, 3.0, 5.9, 8.9, 11.9, 14.8, 17.8, 20.7, 23.7, 26.7, 29.6, 32.1 s; faster-whisper base.en): hook terminal (189 vs 94.8) readable at 0.4 s,
transcript matches the script word for word, packet reaches each stop as it is named, end card SUBSCRIBE. Nothing to fix.
Watch 2/3: not needed (no change after Watch 1).
Lab (real, extender_lab.sh / lab_output.txt): netns router/ext/laptop on one bridge; the extender has ONE interface and both its receive and transmit
go through one 200 Mbit/s htb (ifb0) = one radio on one channel. iperf3 1 hop 189 Mbit/s, 2 hops via the extender 94.8 Mbit/s.
Facts: single-radio repeater receives and retransmits on the same channel, half-duplex air -> ~half throughput; dedicated backhaul (other band, Ethernet) avoids it;
placement halfway with a good signal from the router (-67 dBm rule of thumb, same figure as 12-31-01).
