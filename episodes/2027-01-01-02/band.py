#!/usr/bin/env python3
"""Wi-Fi channel number -> centre frequency and band (802.11 channel plan, 2.4 and 5 GHz)."""
import sys
for a in sys.argv[1:]:
    ch = int(a)
    if 1 <= ch <= 13:
        f, band = 2407 + 5 * ch, "2.4 GHz"
    elif ch == 14:
        f, band = 2484, "2.4 GHz"
    elif 32 <= ch <= 177:
        f, band = 5000 + 5 * ch, "5 GHz"
    else:
        f, band = None, "?"
    print(f"channel {ch:<3} = {f} MHz  {band}")
