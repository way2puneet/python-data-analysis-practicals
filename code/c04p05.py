import pandas as pd

data = {"roll": ["R01", "R02", "R03", "R04"],
        "name": ["Ravi", "Sita", "Arjun", "Meena"],
        "degree": ["BSc", "BCom", "BSc", "BA"],
        "marks": [78, 85, 62, 91]}
students = pd.DataFrame(data)
print(students)
print(type(students["marks"]))
