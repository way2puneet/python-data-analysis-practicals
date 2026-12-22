import numpy as np

# Step 1: Create arrays of different dimensions
marks_1d = np.array([78, 85, 62, 91, 70])
marks_2d = np.array([[78, 85, 62],
                     [91, 70, 88]])
marks_3d = np.array([[[78, 85], [62, 91]],
                     [[70, 88], [55, 67]]])

print("1-D array:", marks_1d)
print("2-D array:")
print(marks_2d)
print("3-D array:")
print(marks_3d)

# Step 2: Display the attributes of each array
print("\nAttributes  ndim  shape      size  dtype  itemsize")
for name, arr in [("1-D", marks_1d), ("2-D", marks_2d), ("3-D", marks_3d)]:
    print(f"{name:<11} {arr.ndim:<5} {str(arr.shape):<10} {arr.size:<5} "
          f"{str(arr.dtype):<6} {arr.itemsize}")

# Step 3: Create arrays with NumPy functions
print("\nzeros :", np.zeros(4))
print("ones  :", np.ones(3, dtype=int))
print("full  :", np.full(3, 50))
print("arange:", np.arange(10, 31, 5))
print("linspace:", np.linspace(0, 1, 5))
print("Identity matrix:")
print(np.eye(3, dtype=int))

# Step 4: Manipulate the shape of an array
values = np.arange(1, 13)
table = values.reshape(3, 4)
print("\nReshaped to 3 x 4:")
print(table)
print("Reshaped to 2 x 2 x 3:")
print(values.reshape(2, 2, -1))
print("Flattened again:", table.ravel())

# Step 5: Explore data types
cities = np.array(["Guntur", "Nellore", "Visakhapatnam"])
passed = np.array([True, False, True])
heights = np.array([152.5, 160.0, 148.75])
for arr in (marks_1d, heights, passed, cities):
    print(arr, "->", arr.dtype)

prices = np.array([12.8, 45.5, 7.2], dtype=np.float32)
print("\nSet with dtype   :", prices, prices.dtype)
print("Converted to int :", prices.astype(np.int32))
print("Text to numbers  :", np.array(["101", "205", "350"]).astype(int))
print("Numbers to bool  :", np.array([0, 3, 0, 7]).astype(bool))
