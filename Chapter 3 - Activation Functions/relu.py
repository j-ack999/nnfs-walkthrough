# if the value is greater than zero, it activates, and will stay as that number
# if the value is less than, or equal to zero, it does not activate, and the value becomes zero

from numpy import random
import numpy as np

input = np.random.randint(-10,10, size=(10))
output = []

for i in input: 
    if i > 0: 
        output.append(int(i)) # append the value at i to the output array. basically move it from one array to the other, but still keeping the input array as it was 
    else: 
        output.append(0)

print("Initial Input: " ,input)
print("Initial Output: " ,output)

