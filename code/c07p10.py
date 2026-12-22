import pandas as pd

sales = pd.Series([44, 38, 46, 120, 42, 50, 41, 8, 45],
                  index=["D1", "D2", "D3", "D4", "D5",
                         "D6", "D7", "D8", "D9"])

capped = sales.clip(lower=33.5, upper=53.5)
print(pd.DataFrame({"sales": sales, "capped": capped}))
