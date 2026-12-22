import pandas as pd

rain = pd.Series([112.5, 98.0, 134.2, 87.6],
                 index=["Guntur", "Nellore", "Kakinada", "Kurnool"],
                 name="Rainfall_mm")
print(rain)
print("Name:", rain.name)
print("Index:", rain.index)
print("Rainfall in Kakinada:", rain["Kakinada"])
