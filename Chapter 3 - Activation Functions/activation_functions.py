# activation functions are applied to the output of a neuron or a layer of neurones to modify the output. 

# sigmoid function is useful since we still have information about the original value, since we can reverse it. Unlike the step function, where we will have the same value outputted for
# an input of 3 or 5 for example. 

# ReLU - Rectified Linear Unit (Activation Function) 
# same as y = x but it is always at y = zero for any x equal to or less than zero 

# ReLU is considered to be more powerful than the Sigmoid function which is interesting. The bend property is 'very effective' which is something to look into, since I struggle to see how 
# this could be more efficient than the sigmoid function! Also, surely we wont have information about the input for values less than or equal to zero if the output is zero. 

# next is the softmax function 