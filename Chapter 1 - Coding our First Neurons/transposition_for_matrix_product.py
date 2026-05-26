import numpy as np

a = [1, 2, 3]
b = [2, 3, 4]
a = np.array([a])
b = np.array([b]).T
ab = np.dot(a, b)
print(ab)

# page 50 