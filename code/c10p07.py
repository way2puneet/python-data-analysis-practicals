import pandas as pd

idx = pd.MultiIndex.from_product([["Tirupati", "Vijayawada"],
                                  ["Q1", "Q2", "Q3"]],
                                 names=["city", "quarter"])
sales = pd.Series([380, 410, 470, 450, 520, 610], index=idx)

print(sales.unstack())
print()
print(sales.unstack(level=0))
print()
print(sales.unstack().stack().equals(sales))
