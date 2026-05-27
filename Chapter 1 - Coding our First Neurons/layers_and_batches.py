import numpy as np

inputs = [[1, 2, 3, 2.5],
          [2, 5, -1, 2], 
          [-1.5, 2.7, 3.3, -0.8]]

weights = [[4, 22, 1, 2.5],
          [4.3, 6.3, -11, -1], 
          [1.5, 22.7, 0.3, 0.8]]

biases = [ 0.6, 0.2, 0.7]

# convert all to numpy arrays for easy linear algebra 

inputs = np.array(inputs)
weights = np.array(weights)
biases = np.array(biases)


# determine the output using the dot product as well as the numpy library to allow easy transposition of the matrices. 
# The reason that we need to transpose one of the matrices is that when you do matrix multiplication the 
# inner shape dimensions must match. we transpose one of the arrays to achieve this. 

outputs = np.dot(inputs, weights.T) + biases

print(outputs)