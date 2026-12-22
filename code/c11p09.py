import matplotlib.pyplot as plt

months = ["Jun", "Jul", "Aug", "Sep", "Oct", "Nov"]
rain = [110, 160, 150, 170, 230, 120]

plt.figure(figsize=(6, 3))
plt.bar(months, rain, color="teal")
plt.title("Monthly Rainfall in Visakhapatnam")
plt.xlabel("Month")
plt.ylabel("Rainfall (mm)")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.show()
