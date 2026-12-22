import pandas as pd

students = pd.DataFrame({"name": ["Ravi", "Sita", "Arjun", "Meena", "Kiran", "Divya"],
                         "course": ["BSc", "BCom", "BSc", "BA", "BCom", "BSc"],
                         "marks": [78, 85, 62, 85, 70, 78]},
                        index=["R04", "R02", "R06", "R01", "R05", "R03"])
print(students)

# Step 1: Sort by the index and by the column names
print("\nSorted by index:")
print(students.sort_index())
print("\nSorted by index in descending order:")
print(students.sort_index(ascending=False))
print("\nColumns sorted by name:")
print(students.sort_index(axis=1))

# Step 2: Sort by values
print("\nSorted by marks (highest first):")
print(students.sort_values("marks", ascending=False))
print("\nSorted by course, then by marks:")
print(students.sort_values(["course", "marks"], ascending=[True, False]))

# Step 3: Rank values with different methods for ties
students["rank_avg"] = students["marks"].rank(ascending=False)
students["rank_min"] = students["marks"].rank(ascending=False, method="min")
students["rank_dense"] = students["marks"].rank(ascending=False, method="dense")
students["rank_first"] = students["marks"].rank(ascending=False, method="first")
print("\nRanks of marks:")
print(students)
students = students[["name", "course", "marks"]]

# Step 4: Drop entries (rows and columns)
print("\nAfter dropping rows R02 and R05:")
print(students.drop(["R02", "R05"]))
print("\nAfter dropping the column course:")
print(students.drop(columns="course"))
s = pd.Series([10, 20, 30, 40], index=["a", "b", "c", "d"])
print("\nSeries after dropping 'c':")
print(s.drop("c"))

# Step 5: Handle duplicate index labels
sales = pd.Series([520, 480, 610, 390, 455],
                  index=["Guntur", "Nellore", "Guntur", "Ongole", "Nellore"])
print("\nSales with repeated labels:")
print(sales)
print("Index is unique:", sales.index.is_unique)
print("\nAll entries of Guntur:")
print(sales["Guntur"])
print("\nDuplicated labels:", list(sales.index[sales.index.duplicated()]))
print("\nKeep the first entry of each label:")
print(sales[~sales.index.duplicated(keep="first")])
print("\nTotal for each label (groupby level 0):")
print(sales.groupby(level=0).sum())
