import matplotlib.pyplot as plt

import pandas as pd

data=pd.read_csv("csv")
plt.scatter(data['Car'],data['Sales'],c='green')
plt.title("Scatter")
plt.xlabel("a")
plt.ylabel("y")
plt.show()