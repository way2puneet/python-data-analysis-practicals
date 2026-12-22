import numpy as np

# Marks of two students in five unit tests
anil = np.array([70, 72, 68, 71, 69])
bindu = np.array([50, 90, 60, 85, 65])

print("Mean:    ", np.mean(anil), np.mean(bindu))
print("Variance:", np.var(anil), np.var(bindu))
print("Std dev: ", np.std(anil), np.std(bindu))
print("Sample variance of Anil:", np.var(anil, ddof=1))
