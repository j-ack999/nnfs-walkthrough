inputs = [1, 2, 3, 2.5]
# Inputs are the data that we pass into the model to get desired outputs, while the 
# weights are the parameters that we’ll tune later on to get these results

weights1 = [0.2, 0.8, -0.5, 1]
weights2 = [0.5, -0.91, 0.26, -0.5]
weights3 = [-0.26, -0.27, 0.17, 0.87]

bias1 = 2 
bias2 = 3
bias3 = 0.5 


# This neuron sums each input multiplied by that input’s weight, then adds the bias

outputs = [inputs[0]*weights1[0] + inputs[1]*weights1[1] + inputs[2]*weights1[2] + inputs[3]*weights1[3] + bias1, 
           inputs[0]*weights2[0] + inputs[1]*weights2[1] + inputs[2]*weights2[2] + inputs[3]*weights2[3] + bias2, 
           inputs[0]*weights3[0] + inputs[1]*weights3[1] + inputs[2]*weights3[2] + inputs[3]*weights3[3] + bias3]

print(outputs)

# this is a fully connected neural network, every neuron in the crrent layer has connections to every neuron from the previous layer 