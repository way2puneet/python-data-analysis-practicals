# sales is the Series created in Program 5.9
print(sales[~sales.index.duplicated(keep="first")])
print()
print(sales[~sales.index.duplicated(keep="last")])
print()
print(sales[~sales.index.duplicated(keep=False)])
