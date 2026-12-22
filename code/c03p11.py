import numpy as np

rng = np.random.default_rng(5)
cities = np.array(["Guntur", "Nellore", "Kurnool", "Tirupati", "Kakinada"])
rolls = np.arange(101, 121)          # roll numbers 101 to 120

print("One city:", rng.choice(cities))
print("Three cities:", rng.choice(cities, size=3, replace=False))
print("Five rolls:", rng.choice(rolls, size=5, replace=False))
