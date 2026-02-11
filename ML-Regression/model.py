import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv('Grade_Set_1.csv')
print("DataFrame:\n", df)

X = df['Hours_Studied']
Y = df['Test_Grade']

# plt.scatter(X, Y)
# plt.xlabel('Hours Studied')
# plt.ylabel('Test Grade')
# plt.title('Hours Studied vs Test Grade')
# plt.show()
X = X.values.reshape(-1, 1)
Y = Y.values.reshape(-1, 1)

from sklearn.linear_model import LinearRegression
model = LinearRegression()
model.fit(X, Y)
Y_pred = model.predict(X)
plt.scatter(X, Y, color='blue')
plt.plot(X, Y_pred, color='red')
plt.xlabel('Hours Studied')
plt.ylabel('Test Grade')
plt.title('Linear Regression: Hours Studied vs Test Grade')
plt.show()
mse = np.mean((Y - Y_pred) ** 2)
print("Mean Squared Error:", mse)
r2_score = model.score(X, Y)
print("R^2 Score:", r2_score)