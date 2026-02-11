import numpy as np
from sklearn.model_selection import train_test_split

x = np.arange(1,13)
y = np.array([0,1,1,0,1,0,1,1,0,1,0,1])
print(x)
print(y)
x_train, x_test = train_test_split(x, test_size=0.33, random_state=42)
y_train, y_test = train_test_split(y, test_size=0.33, random_state=42)
print("x_train:", x_train)
print("x_test:", x_test)
print("y_train:", y_train)
print("y_test:", y_test)    
