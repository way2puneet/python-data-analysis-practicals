# df is the DataFrame created in Program 12.2
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme()
plt.figure(figsize=(6, 4))
sns.scatterplot(data=df, x="hours", y="marks", hue="gender")
plt.title("Study Hours and Marks")
plt.show()
