import numpy as np
import pandas as pd

tests = pd.DataFrame({"age": [45, 32, np.nan, np.nan, 60],
                      "sugar": [110, 145, np.nan, np.nan, np.nan],
                      "bp": [120, np.nan, 135, np.nan, 140],
                      "remark": [np.nan, np.nan, np.nan, np.nan, np.nan]},
                     index=["Ravi", "Sita", "Arun", "Kiran", "Mohan"])

print(tests.dropna(how="all"))
print()
print(tests.dropna(axis=1, how="all"))
print()
print(tests.dropna(thresh=2))
print()
print(tests.dropna(subset=["sugar"]))
