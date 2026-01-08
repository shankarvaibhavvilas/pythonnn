import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

data=pd.read_csv("cars.csv")
c=data["Car"]
d=data["Sales"]
plt.pie(d,labels=c,labeldistance=0.7)
plt.show()