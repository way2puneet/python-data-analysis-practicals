import numpy as np

values = np.arange(1, 13)
print(values)

table = values.reshape(3, 4)
print(table)

blocks = values.reshape(2, 2, 3)
print(blocks)

auto = values.reshape(4, -1)
print(auto.shape)
print(values.shape)
