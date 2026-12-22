import numpy as np

sem1 = [[78, 85, 62], [90, 71, 88], [55, 67, 80], [82, 94, 76]]
sem2 = [[81, 88, 70], [92, 75, 85], [60, 72, 78], [85, 90, 80]]

marks = np.array([78, 85, 62, 90, 71])
class_marks = np.array(sem1)
two_semesters = np.array([sem1, sem2])

for arr in [marks, class_marks, two_semesters]:
    print("ndim:", arr.ndim, " shape:", arr.shape, " size:", arr.size,
          " dtype:", arr.dtype, " itemsize:", arr.itemsize)
