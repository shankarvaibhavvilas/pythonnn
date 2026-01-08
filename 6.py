import seaborn as sns
import matplotlib.pyplot as plt
tips = sns.load_dataset("tips")

#sns.set(style="white")
sns.scatterplot(x="total_bill", y="tip", data=tips)

#sns.despine()

plt.xlabel("Total Bill")
plt.ylabel("Tip Amount")
plt.title("Tip Amount vs Total Bill")


plt.show()
