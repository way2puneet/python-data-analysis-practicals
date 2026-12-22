import pandas as pd

city = pd.Series(["Guntur", "Nellore", "Guntur", "Tirupati"])

print(pd.get_dummies(city))
print()
print(pd.get_dummies(city, prefix="city", dtype=int))
