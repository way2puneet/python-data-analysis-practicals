import pandas as pd

data = {"name": ["Ravi", "Sita", "Arjun", "Meena", "Kiran", "Divya"],
        "city": ["Visakhapatnam", "Vijayawada", "Visakhapatnam",
                 "Guntur", "Kakinada", "Visakhapatnam"],
        "degree": ["BSc", "BCom", "BSc", "BA", "BSc", "BCom"],
        "marks": [78, 85, 62, 91, 55, 88],
        "fee": [42000, 38000, 42000, 30000, 42000, 38000]}
rolls = ["R01", "R02", "R03", "R04", "R05", "R06"]
students = pd.DataFrame(data, index=rolls)
print(students)
