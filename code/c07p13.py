import pandas as pd

marks = pd.DataFrame({"maths": [92, 67, 45, 78],
                      "stats": [85, 72, 58, 90],
                      "python": [88, 60, 52, 95]},
                     index=["Ravi", "Sita", "Arun", "Divya"])

print(marks.apply(lambda col: col.max() - col.min()))
print()
print(marks.apply(lambda row: row.sum(), axis=1))
print()
print(marks.apply(lambda row: row.mean(), axis=1).round(2))
