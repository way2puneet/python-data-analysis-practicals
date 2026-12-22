# df is the DataFrame created in Program 12.2
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme()
slope, intercept = np.polyfit(df["hours"], df["marks"], 1)
print("Slope:", round(slope, 2))
print("Intercept:", round(intercept, 2))

plt.figure(figsize=(6, 4))
sns.regplot(data=df, x="hours", y="marks")
plt.title("Regression Line of Marks on Study Hours")
plt.show()
