import pandas as pd

wide = pd.DataFrame({"Q1": [380, 450], "Q2": [410, 520],
                     "Q3": [470, 610]},
                    index=["Tirupati", "Vijayawada"])
wide.index.name = "city"
wide.columns.name = "quarter"

stacked = wide.stack()
print(stacked)
print()
print(type(stacked))
print(stacked.index.names)
print()
print(stacked.reset_index(name="sales"))
