import os
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [42, 48, 45, 60, 72, 68]

plt.figure(figsize=(6, 3))
plt.plot(months, sales, marker="o")
plt.title("Monthly Sales of the Vijayawada Branch")
plt.savefig("sales_chart.png", dpi=200)
plt.savefig("sales_chart.pdf")
print("PNG file created:", os.path.exists("sales_chart.png"))
print("PDF file created:", os.path.exists("sales_chart.pdf"))
plt.show()
