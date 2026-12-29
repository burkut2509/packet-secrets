#!/usr/bin/env python3
"""Classic Bluetooth (BR/EDR): 79 channels of 1 MHz, 2402-2480 MHz, slot = 625 us (up to 1600 hops/s)."""
chans = [2402 + k for k in range(79)]
slot_us = 625
print(f"{len(chans)} channels, {chans[0]}-{chans[-1]} MHz")
print(f"up to {round(1_000_000 / slot_us)} hops/s, 1 per {slot_us} us")
wifi_ch6 = range(2437 - 10, 2437 + 10 + 1)  # Wi-Fi channel 6, 20 MHz wide
overlap = sum(1 for c in chans if c in wifi_ch6)
print(f"in Wi-Fi ch 6: {overlap} of {len(chans)}")
