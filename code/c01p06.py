import numpy as np

attendance = np.zeros(5)        # 5 days, nothing recorded yet
print(attendance)
weights = np.ones((2, 3))       # 2 rows and 3 columns of 1.0
print(weights)
fees = np.full((2, 4), 500)     # fee of 500 rupees in every cell
print(fees)
print(np.eye(3))                # identity array
print(np.eye(3, 4))
