import numpy as np

names = np.array(["Ravi", "Sita", "Kiran", "Anu", "Hari", "Meena"])
marks = np.array([78, 35, 62, 91, 29, 55])

mask = marks >= 60
print(mask)
print(marks[mask])
print(names[mask])
print(marks[marks < 40])
print("Students with 60 or more:", mask.sum())
