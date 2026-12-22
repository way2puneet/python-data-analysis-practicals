import pandas as pd

text = """Monthly Sales Report
Branch: Vijayawada
Jan,52000,310
Feb,48500,295
Mar,61200,342
"""
with open("vja_sales.csv", "w") as f:
    f.write(text)

sales = pd.read_csv("vja_sales.csv", skiprows=2, header=None,
                    names=["month", "sales", "bills"])
print(sales)
