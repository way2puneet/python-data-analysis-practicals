import pandas as pd

data = pd.DataFrame({"nm": ["Ravi", "Sita", "Arjun", "Sita", "Meena", "Ravi"],
                     "cty": ["guntur", "nellore", "kurnool", "nellore",
                             "ongole", "guntur"],
                     "amt": [520, 480, 610, 480, 9500, 455]},
                    index=["b1", "b2", "b3", "b4", "b5", "b6"])
print("Original data:")
print(data)

# Step 1: Rename axis indexes (row labels and column labels)
data = data.rename(columns={"nm": "name", "cty": "city", "amt": "amount"})
print("\nColumns renamed with a dictionary:")
print(data)
data = data.rename(index=str.upper)
print("\nRow labels changed to upper case with a function:")
print(data)
data.index = data.index.map(lambda label: "Bill-" + label[1:])
data.columns = data.columns.str.title()
print("\nIndex mapped and columns changed to title case:")
print(data)
data = data.rename_axis(index="bill_no", columns="field")
print("\nNames given to the two axes:")
print(data)
data = data.rename_axis(index=None, columns=None)

# Step 2: Remove duplicates
print("\nduplicated() marks rows that repeat an earlier row:")
print(data.duplicated())
print("\nAfter drop_duplicates():")
print(data.drop_duplicates())
print("\nUnique names only (subset='Name', keep='last'):")
print(data.drop_duplicates(subset="Name", keep="last"))
data = data.drop_duplicates()

# Step 3: Detect and filter outliers with the IQR rule
q1 = data["Amount"].quantile(0.25)
q3 = data["Amount"].quantile(0.75)
iqr = q3 - q1
lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
print(f"\nQ1 = {q1}, Q3 = {q3}, IQR = {iqr}")
print(f"Lower fence = {lower}, upper fence = {upper}")
outliers = data[(data["Amount"] < lower) | (data["Amount"] > upper)]
print("\nOutliers:")
print(outliers)
clean = data[data["Amount"].between(lower, upper)]
print("\nData after filtering out the outliers:")
print(clean)

# Step 4: Cap the outliers instead of removing them
capped = data.copy()
capped["Amount"] = capped["Amount"].clip(lower=lower, upper=upper)
print("\nAmounts capped with clip():")
print(capped)
