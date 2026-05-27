import numpy as np
#                            #
inputs = [[1, 2, 3, 2.5],
          [2, 5, -1, 2], 
          [-1.5, 2.7, 3.3, -0.8]]
#                            #

##############################
weights = [[4, 22, 1, 2.5],
          [4.3, 6.3, -11, -1], 
          [1.5, 22.7, 0.3, 0.8]]
biases = [ 0.6, 0.2, 0.7]
##############################
weights2 = [[5, -5, 5.6],
          [4.3, 7.3, -11], 
          [9.3, 1.6, 4.2]]
biases2 = [4.6, 6.6, 1.1]
##############################

inputs = np.array(inputs)
weights = np.array(weights)
biases = np.array(biases)

weights2 = np.array(weights2)
biases2 = np.array(biases2)


layer1_outputs = np.dot(inputs, weights.T) + biases

layer2_outputs = np.dot(layer1_outputs, weights2.T) + biases2

print(layer2_outputs)