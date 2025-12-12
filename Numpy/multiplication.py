import numpy as np

inputs = np.array([1.2, 0.5, 2.0])
weights = np.array([0.8, 0.4, 0.5])
bias = 0.1

Output = (inputs * weights) + bias
print("Output using element-wise multiplication: ", Output)

Output2 = (inputs @ weights) + bias
print("Output using dot product: ", Output2)