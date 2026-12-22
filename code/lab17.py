import pandas as pd

bills = pd.DataFrame({"city": ["Guntur", "Nellore", "Guntur", "Kurnool", "Nellore",
                               "Guntur", "Kurnool", "Nellore"],
                      "section": ["Grocery", "Dairy", "Dairy", "Grocery", "Grocery",
                                  "Grocery", "Dairy", "Dairy"],
                      "amount": [850, 300, 250, 620, 540, 410, 180, 360],
                      "items": [12, 4, 3, 9, 8, 6, 2, 5]})
print(bills)

# Step 1: Summary statistics of the whole data
print("\nSummary of the numeric columns:")
print(bills.describe().round(2))

# Step 2: Group by one category
by_city = bills.groupby("city")
print("\nTotal amount of each city:")
print(by_city["amount"].sum())
print("\nAverage amount of each city:")
print(by_city["amount"].mean().round(2))
print("\nNumber of bills in each city:")
print(by_city.size())

# Step 3: Group by two categories
print("\nTotal amount by city and section:")
print(bills.groupby(["city", "section"])["amount"].sum())
print("\nThe same result as a table (unstack):")
print(bills.groupby(["city", "section"])["amount"].sum().unstack(fill_value=0))

# Step 4: Several statistics at once with agg()
print("\nSeveral statistics of amount for each city:")
print(by_city["amount"].agg(["count", "sum", "mean", "min", "max"]).round(2))
print("\nDifferent statistics for different columns (named aggregation):")
print(bills.groupby("section").agg(total_amount=("amount", "sum"),
                                   average_items=("items", "mean"),
                                   bills=("amount", "count")))

# Step 5: Summary statistics by the levels of a hierarchical index
indexed = bills.set_index(["city", "section"])
print("\nTotal by the level city:")
print(indexed["amount"].groupby(level="city").sum())
print("\nMaximum by the level section:")
print(indexed["amount"].groupby(level="section").max())

# Step 6: Add a group statistic to every row with transform()
bills["city_avg"] = by_city["amount"].transform("mean").round(2)
bills["above_avg"] = bills["amount"] > bills["city_avg"]
print("\nEach bill compared with the average of its city:")
print(bills)
