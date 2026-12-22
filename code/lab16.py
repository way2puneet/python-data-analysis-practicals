import pandas as pd

# Quarterly sales (Rs. thousand) of a retail chain in long format
long = pd.DataFrame({"city": ["Tirupati", "Tirupati", "Tirupati",
                              "Vijayawada", "Vijayawada", "Vijayawada"],
                     "quarter": ["Q1", "Q2", "Q3", "Q1", "Q2", "Q3"],
                     "sales": [420, 465, 510, 480, 455, 530]})
print("Long table:")
print(long)

# Step 1: Pivot the long table into a wide table
wide = long.pivot(index="city", columns="quarter", values="sales")
print("\nWide table with pivot():")
print(wide)

# Step 2: pivot_table() combines duplicate entries
bills = pd.DataFrame({"city": ["Guntur", "Guntur", "Nellore", "Guntur", "Nellore"],
                      "section": ["Grocery", "Grocery", "Grocery", "Dairy", "Dairy"],
                      "amount": [850, 650, 400, 300, 250]})
print("\nBills:")
print(bills)
print("\npivot_table() with sum:")
print(bills.pivot_table(index="city", columns="section", values="amount",
                        aggfunc="sum", fill_value=0))

# Step 3: Stack - columns become an inner row level
stacked = wide.stack()
print("\nwide.stack() gives a Series with a hierarchical index:")
print(stacked)

# Step 4: Unstack - an index level becomes columns
print("\nstacked.unstack() (inner level to columns):")
print(stacked.unstack())
print("\nstacked.unstack(level=0) (outer level to columns):")
print(stacked.unstack(level=0))

# Step 5: Hierarchical indexing
sales = pd.Series([420, 465, 480, 455],
                  index=[["Tirupati", "Tirupati", "Vijayawada", "Vijayawada"],
                         ["Q1", "Q2", "Q1", "Q2"]])
print("\nSeries with a two-level index:")
print(sales)
print("Levels:", sales.index.levels)
print("\nAll quarters of Vijayawada:")
print(sales["Vijayawada"])
print("\nQ2 of every city (selection on the inner level):")
print(sales.loc[:, "Q2"])
print("\nOne value (Tirupati, Q1):", sales.loc[("Tirupati", "Q1")])

store = long.set_index(["city", "quarter"])
print("\nDataFrame with a hierarchical index from two columns:")
print(store)
print("\nSwap the levels and sort:")
print(store.swaplevel().sort_index())
print("\nBack to ordinary columns with reset_index():")
print(store.reset_index().head(3))
