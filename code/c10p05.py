import pandas as pd

bills = pd.DataFrame({"city": ["Tirupati", "Tirupati", "Vijayawada",
                               "Vijayawada", "Vijayawada"],
                      "quarter": ["Q1", "Q2", "Q1", "Q1", "Q2"],
                      "sales": [380, 410, 300, 150, 520]})

print(bills.pivot_table(index="city", columns="quarter",
                        values="sales", aggfunc="sum"))
print()
print(bills.pivot_table(index="city", columns="quarter",
                        values="sales", aggfunc="mean"))
