import re
import pandas as pd

customers = pd.DataFrame({
    "name": ["Ravi Kumar", "sita devi", "ARUN rao", "Priya  Reddy"],
    "mobile": ["9848012345", "98480-12345", "7702345678", "123456"],
    "email": ["ravi@gmail.com", "sita.devi@yahoo.co.in", "arun@", "priya@apsrtc.gov.in"],
    "vehicle": ["AP 31 BK 4521", "AP 16 CX 908", "TS 09 EA 1234", "AP 39 Z 77"],
    "price": ["Rs. 1,250", "Rs 980", "1,05,000", "Rs.75"]})
print(customers)

# Step 1: String operations on a DataFrame column
customers["name"] = (customers["name"].str.replace(r"\s+", " ", regex=True)
                                      .str.title())
print("\nNames with extra spaces removed and title case:")
print(customers["name"])
print("\nFirst names:", list(customers["name"].str.split().str[0]))

# Step 2: Regular expressions with the re module
text = "Order 1043 of 12-03-2025 from Guntur, PIN 522001, amount 2450."
print("\nre.findall digits :", re.findall(r"\d+", text))
print("re.search PIN     :", re.search(r"PIN (\d{6})", text).group(1))
print("re.match 'Order'  :", bool(re.match(r"Order", text)))
print("re.sub date       :", re.sub(r"\d{2}-\d{2}-\d{4}", "<date>", text))
print("re.split          :", re.split(r"[,.]\s*", "rice, dal.oil,  sugar"))

# Step 3: Validate columns with patterns
customers["mobile_ok"] = customers["mobile"].str.fullmatch(r"[6-9]\d{9}")
customers["email_ok"] = customers["email"].str.match(r"^[\w.]+@[\w]+(\.[\w]+)+$")
print("\nValid mobile numbers and email addresses:")
print(customers[["mobile", "mobile_ok", "email", "email_ok"]])

# Step 4: Extract parts of text into new columns
parts = customers["vehicle"].str.extract(r"([A-Z]{2}) (\d{2}) ([A-Z]{1,2}) (\d{1,4})")
parts.columns = ["state", "district", "series", "number"]
print("\nParts of vehicle numbers with str.extract():")
print(parts)
customers["domain"] = customers["email"].str.extract(r"@(.+)$")[0]
print("\nEmail domains:")
print(customers[["email", "domain"]])

# Step 5: Clean text with a pattern and convert to numbers
customers["amount"] = (customers["price"].str.replace(r"[^\d]", "", regex=True)
                                         .astype(int))
print("\nPrices cleaned with a pattern:")
print(customers[["price", "amount"]])
print("\nCustomers from Andhra Pradesh (vehicle starts with AP):")
print(customers.loc[customers["vehicle"].str.contains(r"^AP"), ["name", "vehicle"]])
print("\nCount of digits in each mobile:", list(customers["mobile"].str.count(r"\d")))
