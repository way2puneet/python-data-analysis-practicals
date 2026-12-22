import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [42, 48, 45, 60, 72, 68]
branches = ["Tirupati", "Vijayawada", "Guntur"]
totals = [310, 335, 306]

fig, axes = plt.subplots(1, 2, figsize=(6, 3))
axes[0].plot(months, sales, marker="o")
axes[0].set_title("Vijayawada: Monthly Sales")
axes[1].bar(branches, totals, color="orange")
axes[1].set_title("Half-Yearly Sales")
plt.tight_layout()
plt.show()
