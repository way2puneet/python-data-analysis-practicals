import numpy as np

# Marks of 3 students in 4 subjects for 2 semesters
marks = np.array([[[78, 85, 62, 70], [90, 71, 88, 65], [55, 67, 80, 72]],
                  [[81, 88, 70, 74], [92, 75, 85, 69], [60, 72, 78, 77]]])

by_subject = marks.swapaxes(1, 2)
print(marks.shape, by_subject.shape, marks.T.shape)
print(by_subject[0])

by_subject[0, 0, 0] = 80
print(marks[0, 0])
