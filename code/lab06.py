import pandas as pd

students = pd.DataFrame({"name": ["Ravi", "Sita", "Arjun", "Meena", "Kiran", "Divya"],
                         "course": ["BSc", "BCom", "BSc", "BA", "BCom", "BSc"],
                         "city": ["Guntur", "Nellore", "Guntur", "Kurnool",
                                  "Ongole", "Nellore"],
                         "marks": [78, 85, 62, 91, 70, 88]},
                        index=["R01", "R02", "R03", "R04", "R05", "R06"])
print(students)

# Step 1: Select one column (Series) and several columns (DataFrame)
print("\nOne column:")
print(students["marks"])
print("\nTwo columns:")
print(students[["name", "marks"]])

# Step 2: Select rows and columns by label with loc
print("\nRow R03:")
print(students.loc["R03"])
print("\nRows R02 to R04, columns name and marks:")
print(students.loc["R02":"R04", ["name", "marks"]])
print("\nSingle value (R05, city):", students.loc["R05", "city"])

# Step 3: Select rows and columns by position with iloc
print("\nFirst row by position:")
print(students.iloc[0])
print("\nRows 1 to 3, columns 0 and 3:")
print(students.iloc[1:4, [0, 3]])
print("\nLast row, last column:", students.iloc[-1, -1])

# Step 4: Filtering with one condition (Boolean indexing)
mask = students["marks"] >= 80
print("\nBoolean mask (marks >= 80):")
print(mask)
print("\nStudents with marks >= 80:")
print(students[mask])

# Step 5: Filtering with several conditions
print("\nBSc students with marks above 70:")
print(students[(students["course"] == "BSc") & (students["marks"] > 70)])
print("\nStudents from Guntur or with marks below 65:")
print(students[(students["city"] == "Guntur") | (students["marks"] < 65)])
print("\nStudents not in BSc:")
print(students[~(students["course"] == "BSc")])

# Step 6: isin(), between() and a condition inside loc
print("\nStudents from Nellore or Ongole:")
print(students[students["city"].isin(["Nellore", "Ongole"])])
print("\nMarks between 70 and 85:")
print(students[students["marks"].between(70, 85)])
print("\nNames of BCom students (loc with a condition):")
print(students.loc[students["course"] == "BCom", "name"])
