import pandas as pd

sales = pd.DataFrame({"q1": [520, 450, 610], "q2": [480, 390, 700]},
                     index=["vja", "gnt", "vsp"])

print(sales.rename(index={"vja": "Vijayawada", "gnt": "Guntur"},
                   columns={"q1": "Apr-Jun", "q2": "Jul-Sep"}))
print()
print(sales.rename(index=str.upper))
print()
sales.columns = ["Quarter 1", "Quarter 2"]
sales = sales.rename_axis("branch")
print(sales)
