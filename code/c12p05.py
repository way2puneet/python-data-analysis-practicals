# df is the DataFrame created in Program 12.2
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme()
plt.figure(figsize=(6, 4))
sns.countplot(data=df, x="stream", hue="gender")
plt.title("Number of Students in Each Stream")
plt.show()
