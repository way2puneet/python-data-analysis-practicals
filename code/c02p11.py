import numpy as np

city = np.array(["Guntur", "Nellore", "Guntur", "Kurnool"])
# Sales (in thousands of rupees) of 4 stores in 3 months
sales = np.array([[120, 135, 150],
                  [110, 160, 175],
                  [140, 190, 130],
                  [100, 145, 155]])

print(sales[city == "Guntur"])
print(sales[sales > 150])
