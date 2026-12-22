import pandas as pd

sales = pd.Series([520, 450, 610, 480, 390],
                  index=["Guntur", "Nellore", "Guntur",
                         "Tirupati", "Nellore"])

print(sales.index.is_unique)
print(sales.index.duplicated())
print(sales.index.duplicated(keep="last"))
print(sales.index.duplicated(keep=False))
