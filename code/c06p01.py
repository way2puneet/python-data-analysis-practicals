import pandas as pd

products = pd.DataFrame({"code": ["P101", "P102", "P103", "P104"],
                         "item": ["Rice 5 kg", "Sugar 1 kg", "Tea, 250 g",
                                  "Soap"],
                         "price": [325, 48, 140, 35],
                         "qty": [40, 75, 30, 120]})
products.to_csv("products_index.csv")
products.to_csv("products.csv", index=False)

with open("products_index.csv") as f:
    print(f.read())
with open("products.csv") as f:
    print(f.read())
