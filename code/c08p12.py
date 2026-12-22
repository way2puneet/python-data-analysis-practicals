import pandas as pd

vehicles = pd.DataFrame({"number": ["AP 31 BK 4521", "AP 39 C 1234",
                                    "AP 16 EA 7788"]})

pattern = r"([A-Z]{2}) (\d{2}) ([A-Z]{1,2}) (\d{4})"
print(vehicles["number"].str.extract(pattern))
print()

pattern = r"(?P<state>[A-Z]{2}) (?P<district>\d{2})"
parts = vehicles["number"].str.extract(pattern)
print(parts)
print()

vehicles["district"] = parts["district"].astype(int)
print(vehicles)
