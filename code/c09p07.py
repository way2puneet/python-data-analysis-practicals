import pandas as pd

sec_a = pd.DataFrame({"name": ["Ravi", "Sita"], "marks": [78, 85]})
sec_b = pd.DataFrame({"name": ["Arun", "Priya"], "marks": [62, 91]})
new = pd.DataFrame({"name": ["Kiran"], "fee": [20000]})

print(pd.concat([sec_a, sec_b]))
print()
print(pd.concat([sec_a, sec_b], keys=["A", "B"]))
print()
print(pd.concat([sec_a, new], ignore_index=True))
