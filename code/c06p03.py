import pandas as pd

df1 = pd.read_csv("products_index.csv")
print(df1)
print()
df2 = pd.read_csv("products_index.csv", index_col=0)
print(df2)
print()
df3 = pd.read_csv("products.csv", index_col="code",
                  usecols=["code", "item", "price"], nrows=2)
print(df3)
