import pandas as pd

data = {"name": ["Ravi", "Sita", "Arjun", "Meena"],
        "theory": [58, 64, 45, 70],
        "practical": [20, 21, 17, 21],
        "fee": [42000, 38000, 42000, 30000]}
students = pd.DataFrame(data)
students["total"] = students["theory"] + students["practical"]
students["college"] = "GDC Guntur"
students["fee"] = students["fee"] * 1.05
print(students)
