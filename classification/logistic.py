import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression

data = pd.read_csv('Grade_Set_1.csv')

print("DataFrame:\n", data)
X = data['Hours_Studied'].values.reshape(-1, 1)
Y = data['Test_Grade'].values
model = LogisticRegression()
model.fit(X, Y)
Y_pred = model.predict(X)
plt.scatter(X, Y, color='blue')
plt.scatter(X, Y_pred, color='red', marker='x')
plt.xlabel('Hours Studied')
plt.ylabel('Test Grade')
plt.title('Logistic Regression: Hours Studied vs Test Grade')
plt.show()
accuracy = model.score(X, Y)
print("Model Accuracy:", accuracy)
