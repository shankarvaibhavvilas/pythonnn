import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data=pd.read_csv("Cars.csv")
plt.title("histogram for distance travelled in kilometers")
plt.hist(data['Car'],bins=5,edgecolor='red')
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.show()