import pandas as pd

stock = pd.DataFrame({"item": ["Rice", "Sugar", "Rice", "Oil"],
                      "qty": [50, 30, 45, 20]},
                     index=["B101", "B102", "B101", "B103"])

print(stock.loc["B102"])
print()
print(stock.loc["B101"])
