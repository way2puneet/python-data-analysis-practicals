import re

print(re.findall(r"Vizag|Visakhapatnam", "Vizag is Visakhapatnam"))
print(re.findall(r"(\w+)@(\w+)\.com", "ravi@gmail.com, sita@yahoo.com"))
print(re.findall(r"\d+.\d+", "Prices: 249.50, 12-34"))
print(re.findall(r"\d+\.\d+", "Prices: 249.50, 12-34"))
print()
print("Line\nTwo")
print(r"Line\nTwo")
