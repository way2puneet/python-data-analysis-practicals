import re

print(re.findall(r"\d+", "Rs 75 and Rs 1250"))
print(re.findall(r"10*", "1 10 100 1000"))
print(re.findall(r"colou?r", "color or colour"))
print(re.findall(r"\d{6}", "Guntur 522002, Tirupati 517501"))
print(re.findall(r"\d{3,4}", "Rs 75, Rs 450, Rs 1250"))
print(re.findall(r"^\w+", "Guntur is in Andhra Pradesh"))
print(re.findall(r"\w+$", "Guntur is in Andhra Pradesh"))
