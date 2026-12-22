import pandas as pd

students = pd.DataFrame({"roll": [101, 102, 103, 104],
                         "name": ["Ravi", "Sita", "Arjun", "Meena"],
                         "city": ["Guntur", "Nellore", "Kurnool", "Ongole"]})
fees = pd.DataFrame({"roll": [102, 101, 104, 105],
                     "fee": [38000, 42000, 40000, 35000]})
print("Students:")
print(students)
print("\nFees:")
print(fees)

# Step 1: Merge on a common column
print("\nMerge on roll (inner join, the default):")
print(pd.merge(students, fees, on="roll"))

# Step 2: Inner, left, right and outer joins
for how in ["inner", "left", "right", "outer"]:
    print(f"\n{how.title()} join:")
    print(pd.merge(students, fees, on="roll", how=how))
print("\nOuter join with an indicator column:")
print(pd.merge(students, fees, on="roll", how="outer", indicator=True))

# Step 3: Merge on key columns with different names
payments = fees.rename(columns={"roll": "roll_no"})
print("\nMerge with left_on='roll' and right_on='roll_no':")
print(pd.merge(students, payments, left_on="roll", right_on="roll_no"))

# Step 4: Join on the index
marks = pd.DataFrame({"marks": [78, 85, 62]}, index=[101, 102, 103])
info = students.set_index("roll")
print("\nJoin on the index with join():")
print(info.join(marks))
print("\nMerge on both indexes:")
print(pd.merge(info, marks, left_index=True, right_index=True))

# Step 5: Concatenate DataFrames along the rows (axis=0)
jan = pd.DataFrame({"branch": ["Vijayawada", "Guntur"], "sales": [52000, 39500]})
feb = pd.DataFrame({"branch": ["Vijayawada", "Guntur"], "sales": [48500, 42000]})
print("\nRows concatenated with ignore_index=True:")
print(pd.concat([jan, feb], ignore_index=True))
print("\nRows concatenated with keys:")
print(pd.concat([jan, feb], keys=["Jan", "Feb"]))

# Step 6: Concatenate along the columns (axis=1)
attendance = pd.DataFrame({"attendance": [92, 85, 78, 88]})
print("\nColumns concatenated (axis=1):")
print(pd.concat([students, attendance], axis=1))
