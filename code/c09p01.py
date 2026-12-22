import pandas as pd

students = pd.DataFrame({"roll": [101, 102, 103],
                         "name": ["Ravi", "Sita", "Arun"],
                         "city": ["Guntur", "Nellore", "Kurnool"]})
fees = pd.DataFrame({"roll": [103, 101, 102],
                     "paid": [18000, 15000, 12000]})

print(pd.merge(students, fees, on="roll"))
print()
print(students.merge(fees))
