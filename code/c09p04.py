import pandas as pd

internal = pd.DataFrame({"roll": [101, 102, 103],
                         "marks": [18, 22, 15]})
external = pd.DataFrame({"roll": [101, 102, 103],
                         "marks": [56, 61, 48]})

print(pd.merge(internal, external, on="roll"))
print()
print(pd.merge(internal, external, on="roll",
               suffixes=("_int", "_ext")))
