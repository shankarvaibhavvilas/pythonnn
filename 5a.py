import matplotlib.pyplot as plt
def link():
  x = [1,2,3,4,5]
  y = [3,2,5,3,7]
  plt.plot(x ,y ,label="Car",c="green")
  plt.xlabel("x")
  plt.ylabel("y")
  plt.title("Car")
  plt.legend()
  plt.show()
link()