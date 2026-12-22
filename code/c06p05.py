import pandas as pd

products = pd.DataFrame({"code": ["P101", "P103"],
                         "item": ["Rice 5 kg", "Tea, 250 g"],
                         "price": [325, 140]})
products.to_csv("products.txt", sep="\t", index=False)
with open("products.txt") as f:
    print(repr(f.read()))
print(pd.read_csv("products.txt", sep="\t"))

text = """station    year   rainfall
Tirupati   2023     934.6
Guntur     2023     812.0
"""
with open("rainfall.txt", "w") as f:
    f.write(text)
print(pd.read_csv("rainfall.txt", sep=r"\s+"))
