import os
import pandas as pd

vja = pd.DataFrame({"month": ["Jan", "Feb", "Mar"],
                    "sales": [52000, 48500, 61200]})
gnt = pd.DataFrame({"month": ["Jan", "Feb", "Mar"],
                    "sales": [39500, 42000, 40800]})
tpt = pd.DataFrame({"month": ["Jan", "Feb", "Mar"],
                    "sales": [45100, 47300, 50900]})

vja.to_excel("vja.xlsx", sheet_name="Vijayawada", index=False)
print("File created:", os.path.exists("vja.xlsx"))

with pd.ExcelWriter("branch_sales.xlsx") as writer:
    vja.to_excel(writer, sheet_name="Vijayawada", index=False)
    gnt.to_excel(writer, sheet_name="Guntur", index=False)
    tpt.to_excel(writer, sheet_name="Tirupati", index=False)
    print(list(writer.sheets))
