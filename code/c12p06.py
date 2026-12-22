# df is the DataFrame created in Program 12.2
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme()
print(df.groupby("stream")["marks"].mean().round(2))

plt.figure(figsize=(6, 4))
sns.barplot(data=df, x="stream", y="marks")
plt.title("Average Marks by Stream")
plt.show()
