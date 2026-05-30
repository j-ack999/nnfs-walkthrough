import numpy as np
import nnfs 
import matplotlib.pyplot as plt
from nnfs.datasets import spiral_data

nnfs.init()

class Layer_Dense: 
    def __init__(self, n_inputs, n_neurons):
        self.weights = 0.01 * np.random.randn(n_inputs, n_neurons)
        self.biases = np.zeros((1, n_neurons)) # think of this like a list of zeros with length of the amount of neurones. This means we have a zeroed bias for each neurone 

    def forward(self, inputs): 
        self.output = np.dot(inputs, self.weights) + self.biases

### perform the forward pass: 

X, y = spiral_data(samples=100, classes=3)

dense1 = Layer_Dense(2,3) # 2 inputs and three neurones (outputs) 

dense1.forward(X)


dense2 = Layer_Dense(3,2)
dense2.forward(dense1.output)





# print(dense1.output)
# print(np.shape(dense1.output))

print(dense2.output)
print(X)
