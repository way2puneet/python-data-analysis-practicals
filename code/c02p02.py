import numpy as np

# Rows: stores in Guntur and Nellore; columns: rice, oil, sugar
quantity = np.array([[40, 25, 30],
                     [35, 20, 45]])
price = np.array([[52, 140, 44],
                  [50, 145, 42]])

amount = quantity * price
print(amount)
