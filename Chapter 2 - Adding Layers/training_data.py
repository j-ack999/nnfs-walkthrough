import numpy as np
import matplotlib.pyplot as plt
from matplotlib import colormaps
import nnfs 
from nnfs.datasets import spiral_data

###

nnfs.init()

X, y = spiral_data(samples=100, classes =3)

plt.scatter(X[:,0], X[:,1], c=y, cmap='brg') # extract all x coordinates and then all of the y coordinates (same syntax as matlab here!)
plt.show()

# print(list(colormaps))