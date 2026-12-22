import numpy as np

# Maximum temperature (°C) in Visakhapatnam for 7 days
temps = np.array([31, 33, 32, 34, 30, 29, 35])

print("First day :", temps[0])
print("Fourth day:", temps[3])
print("Last day  :", temps[-1])
print("First day :", temps[-7])
print(temps[7])
