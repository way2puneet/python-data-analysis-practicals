import json

store = {"name": "Sri Sai Stores",
         "city": "Rajahmundry",
         "open_sunday": False,
         "manager": None,
         "items": ["rice", "dal", "oil"]}
with open("store.json", "w") as f:
    json.dump(store, f, indent=4)

with open("store.json") as f:
    print(f.read())

with open("store.json") as f:
    data = json.load(f)
print(type(data))
print(data["city"], data["items"][1], data["manager"])
