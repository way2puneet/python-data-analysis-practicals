import numpy as np

roll_numbers = np.array([101, 102, 103])
heights = np.array([152.5, 160.0, 148.75])
passed = np.array([True, False, True])
cities = np.array(["Guntur", "Nellore", "Visakhapatnam"])
for arr in [roll_numbers, heights, passed, cities]:
    print(arr, arr.dtype)
# Data type given explicitly
a = np.array([1, 2, 3], dtype=np.float64)
b = np.array([1, 2, 3], dtype="int32")
print(a, a.dtype)
print(b, b.dtype, b.itemsize)
