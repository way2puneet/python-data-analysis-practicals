import numpy as np
import pandas as pd

# Rainfall (mm) on the first days of June
main = pd.Series([12.0, np.nan, 8.5, np.nan], index=[1, 2, 3, 4])
backup = pd.Series([11.0, 4.0, 9.0, 6.5, 2.0], index=[1, 2, 3, 4, 5])
print(main.combine_first(backup))
print()

office = pd.DataFrame({"phone": ["9848012345", np.nan, "9959012345"],
                       "city": [np.nan, "Guntur", "Nellore"]},
                      index=[101, 102, 103])
dept = pd.DataFrame({"phone": ["9000011111", "9440012345", "9866012345"],
                     "city": ["Visakhapatnam", "Tenali", "Tirupati"]},
                    index=[101, 102, 104])
print(office.combine_first(dept))
