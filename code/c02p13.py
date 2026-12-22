import numpy as np

# Marks after adding grace marks; the maximum is 100
marks = np.array([96, 104, 88, 101, 75])
marks[marks > 100] = 100
print(marks)

readings = np.array([12, -3, 7, -1, 9])   # -ve readings are errors
readings[readings < 0] = 0
print(readings)
