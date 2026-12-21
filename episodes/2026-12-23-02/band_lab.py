# Real calculation: centre frequency of 2.4 GHz Wi-Fi channels (802.11: 2407 + 5*ch MHz)
# vs a microwave oven's nominal 2450 MHz, and 5 GHz channel 36 (5000 + 5*ch MHz).
MW = 2450
print("$ python3 band_lab.py")
for ch in (1, 6, 11):
    c = 2407 + 5 * ch
    print(f"Wi-Fi ch {ch:>2}: {c} MHz  oven: {abs(MW-c)} MHz away")
c = 5000 + 5 * 36
print(f"Wi-Fi ch 36: {c} MHz  oven: {c-MW} MHz away")
