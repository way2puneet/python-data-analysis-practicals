import pandas as pd

email = pd.Series(["ravi.k@gmail.com", None, "arun@yahoo.com"])
print(email.str.len())
print()
print(email.str.contains("gmail"))
print()
print(email.fillna("").str.len())
print()

remarks = pd.Series(["Paid by UPI", None, 500, "Paid in cash"])
print(remarks.str.contains("UPI").tolist())
print(remarks.str.contains("UPI", na=False).tolist())
