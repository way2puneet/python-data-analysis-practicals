# df is the DataFrame created in Program 12.2
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme()
print(df.groupby("stream")["marks"].median())

plt.figure(figsize=(6, 4))
sns.boxplot(data=df, x="stream", y="marks")
plt.title("Marks by Stream")
plt.show()
