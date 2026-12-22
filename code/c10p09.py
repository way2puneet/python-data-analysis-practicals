import pandas as pd

bills = pd.DataFrame({"city": ["Guntur", "Tirupati", "Guntur",
                               "Vijayawada", "Tirupati", "Vijayawada",
                               "Guntur", "Vijayawada"],
                      "section": ["Grocery", "Clothing", "Clothing",
                                  "Grocery", "Grocery", "Clothing",
                                  "Grocery", "Grocery"],
                      "amount": [1800, 2400, 1500, 2100,
                                 1200, 3200, 900, 1600]})

total = bills.groupby(["city", "section"])["amount"].sum()
print(total)
print()
print(total.unstack())
