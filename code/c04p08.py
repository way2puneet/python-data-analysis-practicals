import pandas as pd

data = {"name": ["Ravi", "Sita", "Arjun", "Meena", "Kiran"],
        "marks": [78, 85, 62, 91, 55],
        "fee": [42000.0, 38000.0, 42000.0, 30000.0, 42000.0]}
students = pd.DataFrame(data)
students.info()
print(students.describe())
