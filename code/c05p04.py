import pandas as pd

sales = pd.DataFrame({"TV": [12, 15, 10], "Fridge": [8, 6, 9]},
                     index=["Jan", "Feb", "Mar"])

price = pd.Series({"TV": 30, "Fridge": 25, "AC": 40})
print(sales * price)
print()

staff = pd.Series({"Jan": 2, "Feb": 3, "Mar": 2})
print(sales.div(staff, axis="index"))
