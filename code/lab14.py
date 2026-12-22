import numpy as np
import pandas as pd

students = pd.DataFrame({"name": ["Ravi", "Sita", "Arun", "Priya", "Kiran", "Divya"],
                         "city": ["Guntur", "Nellore", "Guntur", "Ongole",
                                  "Nellore", "Guntur"],
                         "stream": ["BSc", "BCom", "BA", "BSc", "BSc", "BCom"],
                         "marks": [78, 85, 62, 91, 70, 66]})
print(students)

# Step 1: Create dummy (indicator) variables
print("\nDummy variables from the column city:")
print(pd.get_dummies(students["city"], dtype=int))
print("\nDummies with a prefix, joined to the data:")
dummies = pd.get_dummies(students["stream"], prefix="stream", dtype=int)
print(students[["name"]].join(dummies))
print("\nget_dummies() on the DataFrame, dropping the first category:")
print(pd.get_dummies(students, columns=["city"], drop_first=True, dtype=int))

# Step 2: Dummy variables from bins of a numeric column
bins = pd.cut(students["marks"], bins=[0, 69, 79, 100],
              labels=["C", "B", "A"])
print("\nGrade dummies from bins of marks:")
print(pd.get_dummies(bins, prefix="grade", dtype=int))

# Step 3: Permutation - shuffle the rows
rng = np.random.default_rng(seed=7)
order = rng.permutation(len(students))
print("\nRandom order of positions:", order)
print("Rows in shuffled order:")
print(students.take(order))
print("\nA permutation of the numbers 1 to 6:", rng.permutation(np.arange(1, 7)))

# Step 4: Random sampling
print("\nSample of 3 students without replacement:")
print(students.sample(n=3, random_state=1))
print("\nSample of 50% of the students:")
print(students.sample(frac=0.5, random_state=2))
boot = students.sample(n=6, replace=True, random_state=3)
print("\nSample of 6 with replacement (rows may repeat):")
print(boot)
print("Different students in the sample:", boot["name"].nunique())
print("\nRandom choice of 5 cities:",
      rng.choice(students["city"].unique(), size=5))
