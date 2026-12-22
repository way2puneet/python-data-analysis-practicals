import pandas as pd

info = pd.DataFrame({"name": ["Ravi", "Sita", "Arun"],
                     "city": ["Guntur", "Nellore", "Kurnool"]},
                    index=[101, 102, 103])
marks = pd.DataFrame({"marks": [85, 78, 90]},
                     index=[102, 101, 104])

print(pd.merge(info, marks, left_index=True, right_index=True))
print()
print(info.join(marks))
print()
print(info.join(marks, how="outer"))
