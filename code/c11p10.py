import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
vijayawada = [42, 48, 45, 60, 72, 68]
guntur = [38, 41, 50, 55, 58, 64]

plt.style.use("ggplot")
plt.plot(months, vijayawada, marker="o", label="Vijayawada")
plt.plot(months, guntur, marker="o", label="Guntur")
plt.title("Monthly Sales (ggplot Style)")
plt.xlabel("Month")
plt.ylabel("Sales (in thousand rupees)")
plt.legend()
plt.show()
