import pandas as pd

data = {"roll": ["R01", "R02", "R03"],
        "name": ["Ravi", "Sita", "Arjun"],
        "marks": [78, 85, 62]}
students = pd.DataFrame(data)
by_roll = students.set_index("roll")
print(by_roll)
print(by_roll.index)
back = by_roll.reset_index()
print(back)
removed = by_roll.reset_index(drop=True)
print(removed)
print("Columns of students:", list(students.columns))
