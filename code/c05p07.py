import pandas as pd

marks = pd.Series([72, 85, 64, 85, 90, 85, 72],
                  index=["Ravi", "Sita", "Arun", "Priya",
                         "Kiran", "Divya", "Mohan"])

ranks = pd.DataFrame({"marks": marks})
for m in ["average", "min", "max", "first", "dense"]:
    ranks[m] = marks.rank(method=m, ascending=False)
print(ranks)
