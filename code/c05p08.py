import pandas as pd

rain = pd.DataFrame({"Jun": [110, 95, 88, 60],
                     "Jul": [140, 160, 150, 105],
                     "Aug": [150, 170, 155, 120],
                     "Sep": [180, 165, 160, 130]},
                    index=["Visakhapatnam", "Vijayawada",
                           "Guntur", "Tirupati"])

print(rain.drop(index="Guntur"))
print()
print(rain.drop(["Aug", "Sep"], axis=1))
print()
print(rain.drop(index="Tirupati", columns=["Jun", "Jul"]))
