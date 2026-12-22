import pandas as pd

orders = pd.DataFrame({"order_id": [1, 2, 3, 4, 5],
                       "cust_id": ["C2", "C1", "C2", "C3", "C2"],
                       "amount": [1200, 450, 800, 2500, 300]})
customers = pd.DataFrame({"cust_id": ["C1", "C2", "C3"],
                          "name": ["Lakshmi", "Rahul", "Farhan"],
                          "city": ["Vijayawada", "Tirupati", "Kakinada"]})

print(pd.merge(orders, customers, on="cust_id"))
