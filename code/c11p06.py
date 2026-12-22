import matplotlib.pyplot as plt

items = ["Rent", "Food", "Education", "Transport", "Savings"]
amount = [12000, 10000, 8000, 4000, 6000]
gap = [0, 0, 0.1, 0, 0]

plt.pie(amount, labels=items, autopct="%1.1f%%",
        explode=gap, startangle=90)
plt.show()
