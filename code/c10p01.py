import pandas as pd

sales = pd.Series([380, 410, 470, 450, 520, 610],
                  index=[["Tirupati", "Tirupati", "Tirupati",
                          "Vijayawada", "Vijayawada", "Vijayawada"],
                         ["Q1", "Q2", "Q3", "Q1", "Q2", "Q3"]])
print(sales)
print()
print(sales.index)
print()
sales.index.names = ["city", "quarter"]
print(sales.index.levels)
print(sales.index.names)
