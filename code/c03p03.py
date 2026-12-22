import numpy as np

prices = np.array([45.25, 99.5, 120.75, 18.49, -3.7])

print("ceil():  ", np.ceil(prices))
print("floor(): ", np.floor(prices))
print("round(): ", np.round(prices))
print("round(1):", np.round(prices, 1))
print("Halves:  ", np.round(np.array([0.5, 1.5, 2.5, 3.5])))
