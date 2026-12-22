import pandas as pd

df = pd.DataFrame({"city": ["Tirupati", "Tirupati", "Tirupati",
                            "Vijayawada", "Vijayawada", "Vijayawada"],
                   "quarter": ["Q1", "Q2", "Q3", "Q1", "Q2", "Q3"],
                   "sales": [380, 410, 470, 450, 520, 610],
                   "expenses": [300, 320, 350, 340, 390, 430]})

store = df.set_index(["city", "quarter"])
print(store)
print()
print(store.index.names)
