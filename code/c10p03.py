# store is the DataFrame created in Program 10.2
sales = store["sales"]
print(sales["Vijayawada"])
print()
print(store.loc["Tirupati"])
print()
print(store.loc[("Vijayawada", "Q2"), "sales"])
print()
print(store.xs("Q1", level="quarter"))
