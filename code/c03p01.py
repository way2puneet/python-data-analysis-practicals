import numpy as np

sides = np.array([4, 7, 10, 15])      # sides of square plots (m)
areas = np.array([16, 50, 90, 225])   # areas of square plots (sq. m)
print("Square of sides:", np.square(sides))
print("Square root of areas:", np.sqrt(areas))
# Profit (+) or loss (-) of four shops in rupees
result = np.array([2500, -1800, 0, -650])
print("Absolute values:", np.abs(result))
