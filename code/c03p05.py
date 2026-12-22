import numpy as np

test1 = np.array([18, 22, 15, 25, 9])    # marks in internal test 1
test2 = np.array([20, 19, 17, 21, 12])   # marks in internal test 2

print("Better of two tests:", np.maximum(test1, test2))
print("Lower of two tests: ", np.minimum(test1, test2))

print("Raised to at least 10:", np.maximum(test1, 10))
print("Highest mark in test 1:", np.max(test1))
