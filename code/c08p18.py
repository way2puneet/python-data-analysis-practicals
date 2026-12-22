import pandas as pd

students = pd.DataFrame({"name": ["Ravi", "Sita", "Arun", "Priya", "Kiran",
                                  "Divya"],
                         "marks": [78, 85, 62, 91, 70, 66]})

print(students.sample(n=3, random_state=1))
print()
boot = students.sample(n=6, replace=True, random_state=3)
print(boot)
print("Different students:", boot["name"].nunique())
print()
print(students.sample(n=8, random_state=1))
