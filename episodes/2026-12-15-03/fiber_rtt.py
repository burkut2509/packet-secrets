# light in glass fiber: c / refractive index (~1.47) -> ~204,000 km/s
C = 299_792.458; N = 1.47
v = C / N  # km/s
for km in (100, 1000, 6000):
    rtt = 2 * km / v * 1000
    print(f"{km:>5} km   min RTT {rtt:5.1f} ms")
