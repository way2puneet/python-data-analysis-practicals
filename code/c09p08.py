import pandas as pd

jan = pd.DataFrame({"Jan": [520, 450, 380]},
                   index=["Vijayawada", "Guntur", "Tirupati"])
feb = pd.DataFrame({"Feb": [470, 610, 300]},
                   index=["Guntur", "Vijayawada", "Nellore"])

print(pd.concat([jan, feb], axis=1))
print()
print(pd.concat([jan, feb], axis=1, join="inner"))
