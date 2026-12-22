# real check, run as: python3 -i mac_check.py   (bit 0x02 of the first byte = locally administered = made-up)
rand=lambda m:int(m[1],16)&2>0
print(rand("3c:22:fb:4a:10:9e"))   # False: universal (factory) address
print(rand("6e:a1:07:52:c3:18"))   # True: locally administered (made-up)
