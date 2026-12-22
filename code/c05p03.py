import pandas as pd

vja = pd.Series([520, 610, 480, 700], index=["Jan", "Feb", "Mar", "Apr"])
gnt = pd.Series([450, 390, 530, 600], index=["Mar", "Feb", "Apr", "May"])

print(vja.add(gnt, fill_value=0))
print()
print(vja.sub(gnt, fill_value=0))
