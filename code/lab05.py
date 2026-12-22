import numpy as np
import pandas as pd

# Step 1: Create a Series from a list, with a custom index, and from a dictionary
marks = pd.Series([78, 85, 62, 91])
print("Series from a list:")
print(marks)

marks = pd.Series([78, 85, 62, 91], index=["Ravi", "Sita", "Arjun", "Meena"],
                  name="Marks")
print("\nSeries with a custom index:")
print(marks)
print("Index :", list(marks.index))
print("Values:", marks.values)

population = pd.Series({"Visakhapatnam": 20.4, "Vijayawada": 17.3,
                        "Guntur": 7.4})
print("\nSeries from a dictionary (population in lakh):")
print(population)

# Step 2: Manipulate a Series
marks["Arjun"] = 65                  # change one value
marks["Kiran"] = 70                  # add a new label
print("\nAfter changing and adding values:")
print(marks)
print("Marks + 5 grace:")
print(marks + 5)

# Step 3: Create a DataFrame from a dictionary of lists
students = pd.DataFrame({"name": ["Ravi", "Sita", "Arjun", "Meena", "Kiran"],
                         "course": ["BSc", "BCom", "BSc", "BA", "BCom"],
                         "city": ["Guntur", "Nellore", "Guntur", "Kurnool",
                                  "Ongole"],
                         "marks": [78, 85, 62, 91, 70]})
print("\nDataFrame from a dictionary:")
print(students)

# Step 4: Create a DataFrame from a NumPy array
sales = pd.DataFrame(np.array([[52, 48, 61], [39, 42, 41]]),
                     index=["Vijayawada", "Guntur"],
                     columns=["Jan", "Feb", "Mar"])
print("\nDataFrame from a NumPy array:")
print(sales)

# Step 5: View and inspect a DataFrame
print("\nShape:", students.shape)
print("Columns:", list(students.columns))
print("\nFirst two rows:")
print(students.head(2))
print("\nSummary of marks:")
print(students["marks"].describe())

# Step 6: Add, change and delete columns; set and reset the index
students["grace"] = students["marks"] + 5
students["result"] = np.where(students["marks"] >= 70, "Pass", "Below 70")
students = students.drop(columns="grace")
students = students.set_index("name")
print("\nAfter adding a column and setting 'name' as the index:")
print(students)
print("\nAfter resetting the index:")
print(students.reset_index().head(3))
