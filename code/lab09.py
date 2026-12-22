import json
import pandas as pd

products = pd.DataFrame({"code": ["P101", "P102", "P103", "P104"],
                         "item": ["Rice 5 kg", "Sugar 1 kg", "Tea, 250 g", "Soap"],
                         "price": [325, 48, 140, 35],
                         "qty": [40, 75, 30, 120]})

# Step 1: CSV format - write and read
products.to_csv("products.csv", index=False)
print("Contents of products.csv:")
with open("products.csv") as f:
    print(f.read())
csv_data = pd.read_csv("products.csv")
print("Read from CSV:")
print(csv_data)
print("\nOnly code and price, with code as the index:")
print(pd.read_csv("products.csv", index_col="code", usecols=["code", "price"]))

# Step 2: TXT format - tab-separated and space-separated text
products.to_csv("products.txt", sep="\t", index=False)
print("\nRead from tab-separated products.txt:")
print(pd.read_csv("products.txt", sep="\t"))

with open("rainfall.txt", "w") as f:
    f.write("station    year   rainfall\n"
            "Tirupati   2024     934.6\n"
            "Guntur     2024     812.0\n")
print("\nRead from space-separated rainfall.txt:")
print(pd.read_csv("rainfall.txt", sep=r"\s+"))

# Step 3: JSON format - write and read
products.to_json("products.json", orient="records", indent=2)
print("\nFirst lines of products.json:")
with open("products.json") as f:
    print("".join(f.readlines()[:7]))
print("Read from JSON:")
print(pd.read_json("products.json"))

store = {"name": "Sri Sai Stores", "city": "Rajahmundry",
         "items": ["rice", "dal", "oil"]}
with open("store.json", "w") as f:
    json.dump(store, f)
with open("store.json") as f:
    print("\nWith the json module:", json.load(f))

# Step 4: Excel format - write one and several worksheets, then read them
products.to_excel("products.xlsx", sheet_name="Products", index=False)
vja = pd.DataFrame({"month": ["Jan", "Feb"], "sales": [52000, 48500]})
gnt = pd.DataFrame({"month": ["Jan", "Feb"], "sales": [39500, 42000]})
with pd.ExcelWriter("branches.xlsx") as writer:
    vja.to_excel(writer, sheet_name="Vijayawada", index=False)
    gnt.to_excel(writer, sheet_name="Guntur", index=False)

print("\nRead from products.xlsx:")
print(pd.read_excel("products.xlsx"))
print("\nWorksheet Guntur of branches.xlsx:")
print(pd.read_excel("branches.xlsx", sheet_name="Guntur"))
all_sheets = pd.read_excel("branches.xlsx", sheet_name=None)
print("\nAll worksheet names:", list(all_sheets))
