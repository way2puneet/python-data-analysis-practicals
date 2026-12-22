import numpy as np

rng1 = np.random.default_rng(2024)
rng2 = np.random.default_rng(2024)
rng3 = np.random.default_rng(99)

print("Seed 2024, first generator: ", rng1.integers(1, 100, size=6))
print("Seed 2024, second generator:", rng2.integers(1, 100, size=6))
print("Seed 99:                    ", rng3.integers(1, 100, size=6))
