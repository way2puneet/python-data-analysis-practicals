import numpy as np

# Marks of one student in 5 subjects
marks = np.array([78, 85, 62, 90, 71])
# Marks of 4 students (rows) in 3 subjects (columns)
sem1 = [[78, 85, 62], [90, 71, 88], [55, 67, 80], [82, 94, 76]]
sem2 = [[81, 88, 70], [92, 75, 85], [60, 72, 78], [85, 90, 80]]
class_marks = np.array(sem1)
two_semesters = np.array([sem1, sem2])
print("One-dimensional array:")
print(marks)
print("Two-dimensional array:")
print(class_marks)
print("Three-dimensional array:")
print(two_semesters)
