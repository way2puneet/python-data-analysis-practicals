# df is the DataFrame created in Program 12.2
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme()
corr = df[["hours", "screen", "marks"]].corr()
print(corr.round(2))

plt.figure(figsize=(6, 4))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm",
            vmin=-1, vmax=1)
plt.title("Correlation Matrix")
plt.show()
