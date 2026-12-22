import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [42, 48, 45, 53, 60, 58]          # Rs. lakh, Vijayawada branch
sales_gnt = [35, 39, 41, 40, 47, 50]      # Rs. lakh, Guntur branch

# Chart 1: Line plot with a title, labels, legend, markers and a grid
plt.figure(figsize=(7, 4))
plt.plot(months, sales, color="tab:blue", marker="o", label="Vijayawada")
plt.plot(months, sales_gnt, color="tab:orange", marker="s", linestyle="--",
         label="Guntur")
plt.title("Monthly Sales of Two Branches")
plt.xlabel("Month")
plt.ylabel("Sales (Rs. lakh)")
plt.legend()
plt.grid(True, alpha=0.4)
plt.show()

# Chart 2: Bar chart
branches = ["CSE", "ECE", "EEE", "MECH", "CIVIL"]
students = [180, 120, 60, 90, 60]
plt.figure(figsize=(7, 4))
plt.bar(branches, students, color="seagreen")
plt.ylim(0, 200)
plt.title("Students in Each Branch")
plt.xlabel("Branch")
plt.ylabel("Number of students")
for i, value in enumerate(students):
    plt.text(i, value + 3, str(value), ha="center")
plt.show()

# Chart 3: Histogram
marks = [35, 42, 48, 51, 55, 58, 61, 62, 64, 67, 68, 70, 72, 73, 75,
         78, 80, 82, 85, 88, 91, 95]
plt.figure(figsize=(7, 4))
plt.hist(marks, bins=[30, 45, 60, 75, 90, 105], color="slateblue",
         edgecolor="black")
plt.title("Distribution of Marks")
plt.xlabel("Marks")
plt.ylabel("Number of students")
plt.show()

# Chart 4: Scatter plot
hours = [2, 3, 4, 5, 5, 6, 7, 8, 9, 10]
scores = [45, 50, 56, 60, 64, 66, 72, 78, 83, 90]
plt.figure(figsize=(7, 4))
plt.scatter(hours, scores, color="crimson")
plt.title("Study Hours and Marks")
plt.xlabel("Study hours per week")
plt.ylabel("Marks")
plt.show()

# Chart 5: Pie chart
expenses = [45, 20, 15, 12, 8]
heads = ["Food", "Rent", "Travel", "Books", "Others"]
plt.figure(figsize=(5, 5))
plt.pie(expenses, labels=heads, autopct="%1.1f%%", startangle=90,
        explode=[0.08, 0, 0, 0, 0])
plt.title("Monthly Expenses of a Student")
plt.show()

# Chart 6: Two charts in one figure, saved as an image file
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
ax1.plot(months, sales, marker="o")
ax1.set_title("Line Plot")
ax2.bar(months, sales, color="orange")
ax2.set_title("Bar Chart")
fig.suptitle("Vijayawada Sales in Two Forms")
plt.tight_layout()
plt.savefig("sales_charts.png", dpi=100)
print("Chart saved as sales_charts.png")
plt.show()
