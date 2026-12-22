import numpy as np

# Daily rainfall (mm) at Tirupati for 8 days
rain = np.array([12, 0, 35, 8, 50, 3, 22, 41])

# Step 1: Indexing with positive and negative positions
print("Rainfall        :", rain)
print("First day       :", rain[0])
print("Third day       :", rain[2])
print("Last day        :", rain[-1])

# Step 2: Slicing
print("Days 2 to 4     :", rain[1:4])
print("First three     :", rain[:3])
print("Last three      :", rain[-3:])
print("Every other day :", rain[::2])
print("Reversed        :", rain[::-1])

# Step 3: Indexing and slicing a two-dimensional array
# Rows: students, columns: Maths, Physics, Chemistry
marks = np.array([[78, 85, 62],
                  [91, 70, 88],
                  [55, 67, 73],
                  [84, 92, 79]])
print("\nMarks table:")
print(marks)
print("Row 2, column 3 :", marks[1, 2])
print("Third row       :", marks[2])
print("Physics column  :", marks[:, 1])
print("First two students, last two subjects:")
print(marks[:2, 1:])

# Step 4: A slice is a view of the original array
part = rain[0:3]
part[:] = 0
print("\nAfter changing the slice:", rain)
rain = np.array([12, 0, 35, 8, 50, 3, 22, 41])   # restore the data
safe = rain[0:3].copy()
safe[:] = 99
print("After changing a copy    :", rain)

# Step 5: Boolean indexing
print("\nHeavy rain (> 30)        :", rain[rain > 30])
print("Days without rain        :", np.where(rain == 0)[0] + 1)
print("Between 10 and 40        :", rain[(rain >= 10) & (rain <= 40)])
print("Below 5 or above 45      :", rain[(rain < 5) | (rain > 45)])
names = np.array(["Ravi", "Sita", "Arjun", "Meena"])
print("Students with Maths >= 80:", names[marks[:, 0] >= 80])
scores = marks.copy()
scores[scores < 60] = 60
print("Marks below 60 raised to 60:")
print(scores)

# Step 6: Fancy indexing with lists of positions
print("\nDays 1, 4 and 8          :", rain[[0, 3, 7]])
print("Rows 4 and 1             :")
print(marks[[3, 0]])
print("Pairs (0,2) and (3,1)    :", marks[[0, 3], [2, 1]])
print("Block of rows 1,3 and columns 0,2:")
print(marks[[1, 3]][:, [0, 2]])
