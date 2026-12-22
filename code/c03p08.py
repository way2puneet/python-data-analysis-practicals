import numpy as np

# Marks of 4 students (rows) in 3 subjects (columns)
marks = np.array([[78, 85, 62],
                  [90, 71, 88],
                  [55, 67, 80],
                  [82, 94, 76]])

print("Total of each student:", np.sum(marks, axis=1))
print("Average of each subject:", np.mean(marks, axis=0))
print("Highest in each subject:", np.max(marks, axis=0))
print("Total of all marks:", np.sum(marks))
