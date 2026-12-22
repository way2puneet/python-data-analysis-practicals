import numpy as np

rng = np.random.default_rng(7)
print(type(rng))
dice = rng.integers(1, 7, size=10)            # ten throws of a die
marks = rng.integers(35, 101, size=(3, 4))    # 3 students, 4 subjects

print("Dice throws:", dice)
print("Random marks:")
print(marks)
