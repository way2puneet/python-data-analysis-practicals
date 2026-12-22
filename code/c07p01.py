import numpy as np
import pandas as pd

patients = pd.DataFrame({"gender": ["M", "F", "M", "F", "M", "M"],
                         "age": [45, 32, np.nan, 28, 50, 60],
                         "city": ["Guntur", None, "Tenali", "Guntur",
                                  "Bapatla", "Guntur"],
                         "sugar": [110, 145, np.nan, 98, np.nan, 130]},
                        index=["Ravi", "Sita", "Arun", "Divya",
                               "Kiran", "Mohan"])

print(patients)
print()
print(patients["sugar"].isna())
print()
print(patients.isna().sum())
print("Total missing values:", patients.isna().sum().sum())
print()
print((patients.isna().mean() * 100).round(2))
