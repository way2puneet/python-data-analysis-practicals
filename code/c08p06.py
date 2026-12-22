import re

text = "Room B12, Floor 3"
print(re.findall(r"\d", text))
print(re.findall(r"\D+", text))
print(re.findall(r"\w+", text))
print(re.findall(r"\s", text))
print(re.findall(r"[A-Z]", text))
print(re.findall(r"[^A-Za-z0-9 ]", text))
print(re.findall(r"B.2", text))
