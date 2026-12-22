import numpy as np

sales = np.array([120, 135, 150, 110, 160, 175])
sales[0:2] = [125, 130]       # corrected entries
print("Corrected:", sales)

part = sales[1:4]
part[0] = 999
print("Slice    :", part)
print("Original :", sales)

part_copy = sales[1:4].copy()
part_copy[0] = 0
print("Copy     :", part_copy)
print("Original :", sales)
