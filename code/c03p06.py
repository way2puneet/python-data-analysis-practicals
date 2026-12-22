import numpy as np

# Number of customers at a Guntur bakery on seven days
customers = np.array([48, 62, 55, 70, 41, 66, 58])
print("Sum:", np.sum(customers))
print("Mean:", np.mean(customers))
print("Median:", np.median(customers))
print("Minimum:", np.min(customers))
print("Maximum:", np.max(customers))
print("Sum as a method:", customers.sum())
print("Day with fewest customers:", np.argmin(customers))
print("Day with most customers:", np.argmax(customers))
print("Running total:", np.cumsum(customers))
