import numpy as np

marks = np.array([78, 35, 62, 40, 29])
print(marks >= 40)
print(marks < 40)
print(marks == 40)

test1 = np.array([55, 60, 72, 48, 66])
test2 = np.array([58, 57, 80, 48, 70])
improved = test2 > test1
print(improved)
print(improved.dtype)
