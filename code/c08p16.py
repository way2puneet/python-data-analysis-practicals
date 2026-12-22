import pandas as pd

orders = pd.DataFrame({"name": ["Ravi", "Sita", "Arun", "Priya"],
                       "city": ["Guntur", "Nellore", "Guntur", "Tirupati"],
                       "amount": [1250, 899, 450, 2300]})

print(pd.get_dummies(orders, columns=["city"], dtype=int))
print()
print(pd.get_dummies(orders, columns=["city"], dtype=int,
                     drop_first=True))
