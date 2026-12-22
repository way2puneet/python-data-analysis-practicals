import numpy as np

prices = np.array([250, 120, 75, 499, 320])

print(prices[[3, 0, 4]])
print(prices[[1, 1, 2]])
print(prices[[-1, 0]])

positions = [4, 2]
print(prices[positions])
