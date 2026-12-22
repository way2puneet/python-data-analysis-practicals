import pandas as pd

fees = pd.DataFrame({"roll": [101, 102, 103],
                     "name": ["Ravi", "Sita", "Arjun"],
                     "city": ["Guntur", "Nellore", "Kurnool"],
                     "fee": [42000, 38000, 42000]})
fees.to_excel("fees.xlsx", sheet_name="Fees", startrow=2, index=False)

data = pd.read_excel("fees.xlsx", header=2, usecols="B,D")
print(data)
print()
data2 = pd.read_excel("fees.xlsx", header=2, usecols=["roll", "city"])
print(data2)
