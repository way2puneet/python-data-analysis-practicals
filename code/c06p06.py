import pandas as pd

students = pd.DataFrame({"name": ["Ravi", "Sita"],
                         "marks": [78.5, 85.0]})
print(students.to_json())

students.to_json("students.json", orient="records", indent=4)
with open("students.json") as f:
    print(f.read())

print(pd.read_json("students.json"))
