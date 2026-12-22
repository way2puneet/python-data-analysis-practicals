import matplotlib.pyplot as plt

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
vizag = [31, 32, 32, 33, 31, 30, 31]
tirupati = [34, 35, 37, 36, 35, 34, 33]
kurnool = [37, 38, 39, 40, 38, 37, 36]

plt.plot(days, vizag, color="blue", marker="o",
         linestyle="-", label="Visakhapatnam")
plt.plot(days, tirupati, color="green", marker="s",
         linestyle="--", label="Tirupati")
plt.plot(days, kurnool, "r^:", linewidth=3, label="Kurnool")
plt.title("Maximum Temperature in One Week")
plt.xlabel("Day")
plt.ylabel("Temperature (°C)")
plt.legend()
plt.show()
