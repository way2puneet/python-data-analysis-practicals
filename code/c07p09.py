import pandas as pd

sales = pd.Series([44, 38, 46, 120, 42, 50, 41, 8, 45],
                  index=["D1", "D2", "D3", "D4", "D5",
                         "D6", "D7", "D8", "D9"])

q1 = sales.quantile(0.25)
q3 = sales.quantile(0.75)
iqr = q3 - q1
lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr
print("Q1:", q1, " Q3:", q3, " IQR:", iqr)
print("Lower fence:", lower, " Upper fence:", upper)
print()

outliers = (sales < lower) | (sales > upper)
print(sales[outliers])
print()
print(sales[~outliers])
