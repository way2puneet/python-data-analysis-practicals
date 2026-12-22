import pandas as pd

bills = pd.DataFrame({"city": ["Guntur", "Tirupati", "Guntur",
                               "Vijayawada", "Tirupati", "Vijayawada",
                               "Guntur", "Vijayawada"],
                      "items": [12, 3, 2, 15, 8, 4, 6, 10],
                      "amount": [1800, 2400, 1500, 2100,
                                 1200, 3200, 900, 1600]})

groups = bills.groupby("city")
print(groups["amount"].agg(["sum", "mean", "max"]))
print()
print(groups.agg(total=("amount", "sum"),
                 bills=("amount", "count"),
                 avg_items=("items", "mean")))
