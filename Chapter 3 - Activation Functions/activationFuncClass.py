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

 

class Activation_ReLU:

    def forward(self,input):
        self.output = np.maximum(0,input)

X, y = spiral_data(samples=100, classes=3)

dense1 = Layer_Dense(2,3)
activation1 = Activation_ReLU()
dense1.forward(X) # pass the data, X, through the neural net making a forward pass doing XW + b
activation1.forward(dense1.output)

print(activation1.output)