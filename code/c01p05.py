import numpy as np

# Prices of four items in rupees
prices = [250, 120, 75, 499]
price_array = np.array(prices)
print(price_array)
print(type(price_array))
# Rainfall (mm) in two cities on three days
rainfall = [[12.5, 30.0, 8.2],
            [20.1, 15.4, 0.0]]
rain_array = np.array(rainfall)
print(rain_array)
print(rain_array.shape)
# Whole numbers and a decimal number in one list
mixed = np.array([10, 20, 30.5, 40])
print(mixed, mixed.dtype)
