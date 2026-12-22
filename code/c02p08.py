import numpy as np

# Marks of 4 students (rows) in 3 subjects (columns)
marks = np.array([[78, 85, 62],
                  [90, 71, 88],
                  [55, 67, 80],
                  [82, 94, 76]])

print(marks[1, 2])
print(marks[1][2])
print(marks[-1, 0])
print("Row 2      :", marks[2, :])
print("Column 1   :", marks[:, 1])
print("Last column:", marks[:, -1])
print("Shape of a column:", marks[:, 1].shape)
