import pandas as pd

students = pd.DataFrame({"course": ["BSc", "BCom", "BSc", "BA", "BCom"],
                         "marks": [78, 85, 62, 91, 70],
                         "fee": [24000, 18000, 24000, 15000, 18000]},
                        index=["Ravi", "Sita", "Arun", "Priya", "Kiran"])

print(students.sort_index())
print()
print(students.sort_index(ascending=False))
print()
print(students.sort_index(axis=1))
