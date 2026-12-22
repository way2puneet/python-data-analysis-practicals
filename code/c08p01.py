import pandas as pd

names = pd.Series(["rAVI kumar", "SITA devi", "arun RAO"])
result = pd.DataFrame({"original": names,
                       "lower": names.str.lower(),
                       "title": names.str.title(),
                       "capitalize": names.str.capitalize()})
print(result)
print()
print(names.upper())
