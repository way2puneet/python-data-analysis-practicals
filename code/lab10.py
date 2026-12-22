import numpy as np
import pandas as pd

# Records of patients at a clinic in Kurnool; NaN marks a missing value
patients = pd.DataFrame({"name": ["Ravi", "Sita", "Arjun", "Meena", "Kiran", "Divya"],
                         "age": [45, np.nan, 38, 52, np.nan, 29],
                         "sugar": [110, 145, np.nan, 160, 98, np.nan],
                         "city": ["Kurnool", "Nandyal", None, "Kurnool",
                                  "Adoni", "Kurnool"]})
print(patients)

# Step 1: Detect missing values
print("\nisna():")
print(patients.isna())
print("\nMissing values in each column:")
print(patients.isna().sum())
print("\nTotal missing values:", patients.isna().sum().sum())
print("Rows with any missing value:")
print(patients[patients.isna().any(axis=1)])

# Step 2: Drop missing values
print("\nDrop rows with any missing value:")
print(patients.dropna())
print("\nDrop rows only where sugar is missing (subset):")
print(patients.dropna(subset=["sugar"]))
print("\nKeep rows with at least 3 non-missing values (thresh=3):")
print(patients.dropna(thresh=3))
print("\nDrop columns that contain missing values:")
print(patients.dropna(axis=1))

# Step 3: Fill missing values
filled = patients.copy()
filled["age"] = filled["age"].fillna(filled["age"].mean())
filled["sugar"] = filled["sugar"].fillna(filled["sugar"].median())
filled["city"] = filled["city"].fillna(filled["city"].mode()[0])
print("\nAge filled with mean, sugar with median, city with mode:")
print(filled)

temps = pd.Series([34.5, np.nan, 36.0, np.nan, np.nan, 35.5],
                  index=["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"])
print("\nTemperatures with forward fill and backward fill:")
print(pd.DataFrame({"original": temps, "ffill": temps.ffill(),
                    "bfill": temps.bfill()}))

# Step 4: Replace missing and wrong values
survey = pd.DataFrame({"income": [25000, -999, 41000, -999],
                       "city": ["Guntur", "guntur", "GNT", "Ongole"]})
print("\nSurvey with sentinel value -999 and inconsistent city names:")
print(survey)
survey["income"] = survey["income"].replace(-999, np.nan)
survey["city"] = survey["city"].replace({"guntur": "Guntur", "GNT": "Guntur"})
print("\nAfter replace():")
print(survey)
survey["income"] = survey["income"].fillna(0)
print("\nAfter filling the remaining NaN with 0:")
print(survey)
