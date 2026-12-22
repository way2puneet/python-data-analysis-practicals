import numpy as np

marks = np.array([78, 35, 62, 91, 29, 55, 44])

print(marks[(marks >= 40) & (marks < 60)])
print(marks[(marks < 40) | (marks > 90)])
print(marks[~(marks >= 40)])
