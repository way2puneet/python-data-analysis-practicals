import numpy as np

# Marks of 2 students (rows) in 3 subjects (columns)
marks = np.array([[78, 85, 62],
                  [90, 71, 88]])

print(marks.T)
print(marks.transpose())
print(marks.shape, marks.T.shape)

fees = np.array([12000, 15000, 18000])
print(fees.T, fees.T.shape)
