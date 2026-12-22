import pandas as pd

sales = {"Jan": 52000, "Feb": 48500, "Mar": 61000}
monthly = pd.Series(sales)
print(monthly)
print("Sales in February:", monthly["Feb"])
