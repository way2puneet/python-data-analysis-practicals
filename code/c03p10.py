import numpy as np

rng = np.random.default_rng(11)

print("random():", rng.random(4))
print("uniform():", np.round(rng.uniform(100, 500, size=4), 2))
print("normal():", np.round(rng.normal(165, 8, size=5), 1))
