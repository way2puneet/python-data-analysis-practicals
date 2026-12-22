import pandas as pd

cities = pd.Series(["  Guntur", "Nellore  ", "  Tirupati  "])
print(cities.tolist())
print(cities.str.strip().tolist())
print(cities.str.lstrip().tolist())
print(cities.str.rstrip().tolist())
print()

customers = pd.DataFrame({"name": ["Ravi", "Sita", "Arun", "Priya", "Kiran"],
                          "city": ["Guntur", " guntur", "GUNTUR ",
                                   "Nellore", "nellore"]})
customers["city"] = customers["city"].str.strip().str.title()
print(customers)
print()
print("Customers from Guntur:", (customers["city"] == "Guntur").sum())
