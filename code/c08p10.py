import re

text = "Call 9848012345 or 7702345678"
print(re.sub(r"\d{6}(\d{4})", r"XXXXXX\1", text))

name = "Ravi    Kumar   Guntur"
print(re.sub(r"\s+", " ", name))

cities = "Guntur, Nellore;Tirupati,  Kurnool"
print(re.split(r"[,;]\s*", cities))
