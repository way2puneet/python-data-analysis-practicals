import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
vijayawada = [42, 48, 45, 60, 72, 68]
guntur = [38, 41, 50, 55, 58, 64]

plt.plot(months, vijayawada, label="Vijayawada")
plt.plot(months, guntur, label="Guntur")
plt.title("Monthly Sales of Two Branches")
plt.xlabel("Month")
plt.ylabel("Sales (in thousand rupees)")
plt.legend(loc="upper left")
plt.show()
