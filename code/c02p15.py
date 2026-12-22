import numpy as np

marks = np.array([[78, 85, 62],
                  [90, 71, 88],
                  [55, 67, 80],
                  [82, 94, 76]])

print(marks[[3, 0]])
print(marks[[2, 0, 2]])
print(marks[[0, 2, 3], [1, 0, 2]])
print(marks[[0, 2]][:, [0, 2]])
