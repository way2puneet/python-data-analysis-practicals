import pandas as pd

students = pd.DataFrame({"roll": [101, 102, 103, 104],
                         "name": ["Ravi", "Sita", "Arun", "Priya"]})
fees = pd.DataFrame({"roll": [102, 104, 105],
                     "paid": [15000, 12000, 18000]})

for kind in ["inner", "left", "right", "outer"]:
    print(kind, "join:")
    print(pd.merge(students, fees, on="roll", how=kind))
    print()
