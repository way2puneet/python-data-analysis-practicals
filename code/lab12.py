import pandas as pd

orders = pd.DataFrame({"item": ["  rice ", "DAL", "Oil", "sugar  ", "rice"],
                       "city_code": ["VJA", "GNT", "TPT", "VJA", "NLR"],
                       "qty": [3, 5, 2, 4, 1],
                       "price": [325, 140, 210, 48, 325]})
print("Orders:")
print(orders)

# Step 1: Transform data with a mapping (dictionary)
city_names = {"VJA": "Vijayawada", "GNT": "Guntur", "TPT": "Tirupati",
              "NLR": "Nellore"}
orders["city"] = orders["city_code"].map(city_names)
print("\nCity names added with map() and a dictionary:")
print(orders[["city_code", "city"]])

# Step 2: Transform data with functions
orders["amount"] = orders["qty"] * orders["price"]
orders["discount"] = orders["amount"].map(lambda a: a * 0.1 if a >= 500 else 0)

def size_class(amount):
    if amount >= 1000:
        return "Large"
    elif amount >= 500:
        return "Medium"
    return "Small"

orders["size"] = orders["amount"].apply(size_class)
print("\nAmount, discount (lambda) and size (function with apply):")
print(orders[["qty", "price", "amount", "discount", "size"]])

print("\napply() on columns (range of qty and price):")
print(orders[["qty", "price"]].apply(lambda col: col.max() - col.min()))
print("\napply() on rows (axis=1):")
print(orders.apply(lambda row: f"{row['qty']} x {row['price']}", axis=1))

# Step 3: Apply string operations
orders["item"] = orders["item"].str.strip().str.title()
print("\nItem names after strip() and title():")
print(orders["item"])
print("\nupper()      :", list(orders["city"].str.upper()))
print("len()        :", list(orders["city"].str.len()))
print("startswith V :", list(orders["city"].str.startswith("V")))
print("contains 'ur':", list(orders["city"].str.contains("ur")))
print("first 3 chars:", list(orders["city"].str[:3]))
print("replace      :", list(orders["item"].str.replace("Oil", "Groundnut Oil")))

full = orders["item"] + " - " + orders["city"]
print("\nJoined text:")
print(full)
print("\nSplit back into two columns:")
print(full.str.split(" - ", expand=True))
