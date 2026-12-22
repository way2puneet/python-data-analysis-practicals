import pandas as pd

reg = pd.DataFrame({"name": ["Ravi", "Sita", "Ravi", "Arun", "Sita"],
                    "roll": ["DS105", "DS112", "DS105", "DS120", "DS112"],
                    "city": ["Tirupati", "Nellore", "Tirupati",
                             "Kurnool", "Chennai"]})

print(reg.duplicated())
print()
print(reg.drop_duplicates())
print()
print(reg.drop_duplicates(subset=["name", "roll"], keep="last"))
