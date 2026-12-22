import numpy as np

marks = np.array([[78, 85, 62],
                  [90, 71, 88],
                  [55, 67, 80],
                  [82, 94, 76]])

block = marks[0:2, 1:3]
print(block)
print(marks[1:, :2])
print(marks[::2, :])

block[0, 0] = 100
print(marks[0])
