import matplotlib.pyplot as plt

marks = [35, 42, 48, 51, 55, 58, 60, 62, 63, 65,
         66, 68, 70, 71, 72, 74, 75, 77, 78, 80,
         82, 84, 85, 88, 95]

counts, edges, bars = plt.hist(marks, bins=5, edgecolor="black")
print("Bin edges:", edges)
print("Counts   :", counts)
plt.show()
