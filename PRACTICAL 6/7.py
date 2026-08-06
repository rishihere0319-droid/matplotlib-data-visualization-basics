import numpy as np
import matplotlib.pyplot as plt

data = np.random.normal(loc=0, scale=1, size=100)

plt.hist(data, bins=20, edgecolor="black", color="teal")
plt.title("Histogram of Normal Distribution")
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.grid(True)
plt.show()
