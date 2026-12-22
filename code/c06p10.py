import pandas as pd

first = pd.read_excel("branch_sales.xlsx")
print(first)
print()
guntur = pd.read_excel("branch_sales.xlsx", sheet_name="Guntur")
print(guntur)
print()
third = pd.read_excel("branch_sales.xlsx", sheet_name=2)
print(third)
