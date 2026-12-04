data = bytes.fromhex("0c070d0d1c450a0b0d451d000c450f0a0d450c1c000b")
print("".join(chr(b ^ 0x65) for b in data))

cipher = "RIJVSUYVJN"
plain = "HELLOWORLD"

# key = cipher - plain, letter by letter (A = 0 ... Z = 25)
key = "".join(chr((ord(c) - ord(p)) % 26 + 65) for c, p in zip(cipher, plain))
print(key)

# check: decrypt with the repeating key KEY
k = "KEY"
print("".join(chr((ord(c) - ord(k[i % 3])) % 26 + 65) for i, c in enumerate(cipher)))

from collections import Counter
text = "GSRH RH Z HVXIVG NVHHZTV GSVIV RH ML KILGRLM".replace(" ", "")
print(len(text), Counter(text).most_common())

from collections import Counter
text = "WKLV FUBSWR VLVWHP LV ZHDN ZKHQ WKH NHB LV VKRUW".replace(" ", "")
print(len(text), Counter(text).most_common())
