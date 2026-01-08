import matplotlib.pyplot as plt
import pandas as pd
df=pd.read_csv("csv")
x = list(df.iloc[:, 0])
y = list(df.iloc[:, 1])
plt.bar(x, y)
plt.title("Used Cars")
plt.xlabel("Cars")
plt.ylabel("Number Sold")
plt.show()
