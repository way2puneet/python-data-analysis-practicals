import pandas as pd

price = pd.Series(["₹1,250", "Rs. 899", "450 rupees", "₹12,500"])

clean = price.str.replace(r"\D", "", regex=True)
print(clean.tolist())

price_value = clean.astype(int)
print(price_value.tolist())
print("Total:", price_value.sum())
