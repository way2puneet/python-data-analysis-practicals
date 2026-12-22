import pandas as pd

# Step 1: Arithmetic between two Series with different labels
vja = pd.Series([52, 48, 61, 57], index=["Jan", "Feb", "Mar", "Apr"])
gnt = pd.Series([39, 44, 42, 46], index=["Mar", "Feb", "Apr", "May"])
print("Vijayawada:")
print(vja)
print("\nGuntur:")
print(gnt)
print("\nvja + gnt (labels are aligned, unmatched labels give NaN):")
print(vja + gnt)
print("\nvja.add(gnt, fill_value=0):")
print(vja.add(gnt, fill_value=0))

# Step 2: Arithmetic between two DataFrames
q1 = pd.DataFrame({"rice": [120, 95], "dal": [40, 35]},
                  index=["Vijayawada", "Guntur"])
q2 = pd.DataFrame({"rice": [110, 105, 90], "oil": [25, 30, 20]},
                  index=["Vijayawada", "Guntur", "Nellore"])
print("\nQuarter 1:")
print(q1)
print("\nQuarter 2:")
print(q2)
print("\nq1 + q2:")
print(q1 + q2)
print("\nq1.add(q2, fill_value=0):")
print(q1.add(q2, fill_value=0))
print("\nq2 - q1 with sub():")
print(q2.sub(q1, fill_value=0))

# Step 3: Arithmetic between a DataFrame and a Series (broadcasting)
marks = pd.DataFrame({"Maths": [78, 91, 55], "Physics": [85, 70, 67],
                      "English": [62, 88, 73]},
                     index=["Ravi", "Sita", "Arjun"])
print("\nMarks:")
print(marks)
grace = pd.Series({"Maths": 5, "Physics": 3, "English": 0})
print("\nMarks + grace for each subject (Series matched to columns):")
print(marks + grace)
first_row = marks.iloc[0]
print("\nDifference from Ravi's marks:")
print(marks - first_row)
bonus = pd.Series({"Ravi": 2, "Sita": 0, "Arjun": 4})
print("\nBonus for each student added along the rows (axis=0):")
print(marks.add(bonus, axis=0))

# Step 4: Operations with a scalar and other methods
print("\nPercentage of 100:")
print(marks / 100)
print("\nmarks.mul(2) for a test out of 200:")
print(marks.mul(2))
