import pandas as pd

data = {"name": ["Ravi", "Sita", "Arjun", "Meena",
                 "Kiran", "Divya", "Rahul", "Anjali"],
        "city": ["Guntur", "Nellore", "Guntur", "Tirupati",
                 "Kurnool", "Nellore", "Guntur", "Kakinada"],
        "marks": [78, 85, 62, 91, 55, 88, 70, 81]}
students = pd.DataFrame(data)
print(students.head())
print(students.tail(3))
