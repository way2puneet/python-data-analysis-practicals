# store is the DataFrame created in Program 10.2
print(store["sales"].groupby(level=0).sum())
print()
print(store["sales"].groupby(level="quarter").mean())
print()
print(store.groupby(level="city").agg(["min", "max"]))
