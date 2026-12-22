import pandas as pd

city = pd.Series(["Vizag", "Guntur", "Vizag", "Nellore"])
print(city.str.replace("Vizag", "Visakhapatnam").tolist())

code = pd.Series(["AP.31.BK", "AP.39.C", "AP.16.EA"])
print(code.str.replace(".", "-", regex=False).tolist())

price = pd.Series(["1,250", "899", "12,500"])
price = price.str.replace(",", "", regex=False).astype(int)
print(price.tolist())
