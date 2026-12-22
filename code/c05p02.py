import pandas as pd

vja = pd.DataFrame({"TV": [12, 15, 10], "Fridge": [8, 6, 9]},
                   index=["Jan", "Feb", "Mar"])
gnt = pd.DataFrame({"Fridge": [5, 7, 4], "AC": [3, 6, 9]},
                   index=["Feb", "Mar", "Apr"])

print(vja + gnt)
