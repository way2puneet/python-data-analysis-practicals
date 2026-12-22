import pandas as pd

students = pd.DataFrame({"roll": [101, 102, 103],
                         "name": ["Ravi", "Sita", "Arun"]})
marks = pd.DataFrame({"roll_no": [102, 103, 101],
                      "marks": [85, 62, 78]})

result = pd.merge(students, marks, left_on="roll", right_on="roll_no")
print(result)
print()
print(result.drop(columns="roll_no"))
