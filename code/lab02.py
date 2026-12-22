import numpy as np

# Units sold by a shop in Vijayawada on four days and the price per unit (Rs.)
units = np.array([20, 35, 15, 40])
price = np.array([25, 30, 45, 20])

# Step 1: Arithmetic operators between two arrays (element-wise)
print("Units           :", units)
print("Price           :", price)
print("units + price   :", units + price)
print("units - price   :", units - price)
print("Amount (u * p)  :", units * price)
print("price / units   :", np.round(price / units, 2))
print("units // 7      :", units // 7)
print("units % 7       :", units % 7)
print("price ** 2      :", price ** 2)

# Step 2: Operations between an array and a single number (scalar)
marks = np.array([45, 72, 38, 90, 66])
print("\nMarks           :", marks)
print("After 5 grace   :", marks + 5)
print("Out of 50       :", marks / 2)
mrp = np.array([250.0, 1200.0, 80.0])
print("Prices with 18% GST:", mrp * 1.18)

# Step 3: Element-wise calculations on two-dimensional arrays
test1 = np.array([[18, 22, 15],
                  [20, 17, 24]])
test2 = np.array([[21, 19, 23],
                  [16, 25, 20]])
print("\nTotal of two tests:")
print(test1 + test2)
print("Average of two tests:")
print((test1 + test2) / 2)

# Step 4: Comparison operators give Boolean arrays
print("\nPassed (>= 40)  :", marks >= 40)
print("Test 2 > Test 1 :")
print(test2 > test1)

# Step 5: Vectorization versus a loop
km = [12, 45, 7, 30]
metres_loop = []
for d in km:
    metres_loop.append(d * 1000)
print("\nWith a loop     :", metres_loop)
print("Vectorized      :", np.array(km) * 1000)
