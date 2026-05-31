from numpy import random
import numpy as np

input = np.random.randint(-10,10, size=(10))
output = []

for i in input: 
    output.append(int(max(0,i)))
    print(output)



        