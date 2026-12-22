import numpy as np

# Sales (in rupees) of four stores in January and February
jan = np.array([52000, 61000, 47500, 58000])
feb = np.array([55500, 59000, 50000, 63500])
print("Total with np.add():  ", np.add(jan, feb))
print("Total with + operator:", jan + feb)
print("Change in sales:", np.subtract(feb, jan))
print("Average of two months:", np.divide(jan + feb, 2))
# Delay of four trains in minutes
minutes = np.array([135, 250, 90, 375])
print("Delay in hours:", np.floor_divide(minutes, 60))
print("Remaining minutes:", np.mod(minutes, 60))
