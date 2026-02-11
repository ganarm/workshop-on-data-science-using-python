import numpy as np
sales = np.array([120,150,180,200,170,160])
print("Reshaped Sales Data (2x3):\n", sales.reshape(2,3))
print("Reshaped Sales Data (3x2):\n", sales.reshape(3,2))
print("Reshaped Sales Data (6x1):\n", sales.reshape(-1,1))
print("Reshaped Sales Data (6x1):\n", sales.reshape(1,-1))

