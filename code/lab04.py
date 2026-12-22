import numpy as np

# Step 1: Unary universal functions (one array)
areas = np.array([16, 25, 49, 100])
change = np.array([-4.5, 2.0, -0.75, 3.25])
print("Areas           :", areas)
print("Sides (sqrt)    :", np.sqrt(areas))
print("Squares         :", np.square(np.array([3, 5, 9])))
print("Absolute change :", np.abs(change))
print("exp(1), exp(2)  :", np.round(np.exp([1, 2]), 4))
print("log10           :", np.log10([10, 100, 1000]))
prices = np.array([48.36, 99.52, 120.75])
print("ceil            :", np.ceil(prices))
print("floor           :", np.floor(prices))
print("round           :", np.round(prices, 1))

# Step 2: Binary universal functions (two arrays)
test1 = np.array([62, 78, 45, 90])
test2 = np.array([70, 74, 52, 88])
print("\nadd             :", np.add(test1, test2))
print("subtract        :", np.subtract(test2, test1))
print("maximum (better):", np.maximum(test1, test2))
print("minimum (lower) :", np.minimum(test1, test2))
print("power           :", np.power([2, 3, 4], 2))

# Step 3: Basic mathematical and statistical functions
sales = np.array([42, 55, 38, 61, 47, 55, 50])   # in Rs. thousand, one week
print("\nDaily sales     :", sales)
print("Total           :", sales.sum())
print("Mean            :", round(sales.mean(), 2))
print("Median          :", np.median(sales))
print("Minimum         :", sales.min(), "on day", sales.argmin() + 1)
print("Maximum         :", sales.max(), "on day", sales.argmax() + 1)
print("Range           :", np.ptp(sales))
print("Variance        :", round(sales.var(), 2))
print("Std deviation   :", round(sales.std(), 2))
print("Running total   :", sales.cumsum())

# Step 4: Statistics along rows (axis=1) and columns (axis=0)
marks = np.array([[78, 85, 62],
                  [91, 70, 88],
                  [55, 67, 73]])
print("\nMarks:")
print(marks)
print("Total of each student (axis=1):", marks.sum(axis=1))
print("Average of each subject (axis=0):", np.round(marks.mean(axis=0), 2))
print("Highest in each subject:", marks.max(axis=0))

# Step 5: Random numbers with a seed
rng = np.random.default_rng(seed=42)
print("\nRandom integers 1-6:", rng.integers(1, 7, size=5))
print("Random decimals   :", np.round(rng.random(3), 3))
print("Random choice     :", rng.choice(["Guntur", "Nellore", "Kurnool", "Ongole"], size=4))
