import numpy as np

profit = np.array([12.8, -3.6, 7.2])     # in thousands of rupees
print(profit.astype(np.int64))

codes = np.array(["101", "205", "350"])
numbers = codes.astype(int)
print(numbers, numbers.dtype)

stock = np.array([0, 3, 0, 7])
print(stock.astype(bool))

print(profit, profit.dtype)
