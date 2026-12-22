# df is the DataFrame created in Program 12.2
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme()
plt.figure(figsize=(6, 4))
sns.histplot(data=df, x="marks", bins=8, kde=True)
plt.title("Distribution of Marks")
plt.show()
