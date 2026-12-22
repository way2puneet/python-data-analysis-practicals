import numpy as np
import pandas as pd

students = pd.DataFrame({"name": ["Ravi", "Sita", "Arun", "Priya", "Kiran"],
                         "marks": [78, 85, 62, 91, 70]})

rng = np.random.default_rng(7)
order = rng.permutation(5)
print(order)
print()
print(students.take(order))
print()
print(students.iloc[order])
