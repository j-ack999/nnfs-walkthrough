list = [1, 2, 3] # this is a list 

lol = [[1, 5],[2, 3]] # a list of lists 

import numpy as np 

inputs = [1, 2, 3, 2.5]
weights = [[0.2, 0.8, -0.5 ,1], 
           [0.5, -0.91, 0.26, -0.5],
           [-0.26, -0.27, 0.17, 0.87]
           ]

biases = [2, 3, 0.5]

outputs = np.dot(weights, inputs) + biases

# this is the mathematical operation of: Y = W·x + b
print(outputs)

# When we add two vectors using NumPy, each i-th element is added together, resultin in a new vector of the same size.

