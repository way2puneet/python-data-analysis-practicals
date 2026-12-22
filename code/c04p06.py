import numpy as np
import pandas as pd

scores = np.array([[78, 65, 82],
                   [85, 90, 76],
                   [62, 70, 58],
                   [91, 88, 95]])
df1 = pd.DataFrame(scores)
print(df1)
df2 = pd.DataFrame(scores,
                   columns=["Maths", "Stats", "Python"],
                   index=["Ravi", "Sita", "Arjun", "Meena"])
print(df2)
