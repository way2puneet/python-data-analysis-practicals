import pandas as pd

long = pd.DataFrame({"city": ["Tirupati", "Tirupati", "Tirupati",
                              "Vijayawada", "Vijayawada", "Vijayawada"],
                     "quarter": ["Q1", "Q2", "Q3", "Q1", "Q2", "Q3"],
                     "sales": [380, 410, 470, 450, 520, 610]})

wide = long.pivot(index="city", columns="quarter", values="sales")
print(wide)
print()
print(wide.loc["Vijayawada", "Q3"])
