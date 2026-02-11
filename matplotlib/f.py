# scatter plot
import matplotlib.pyplot as plt
advertising_cost = [10, 20, 30, 40, 50]   # in thousands
sales = [15, 25, 35, 45, 55]              # in thousands
plt.scatter(advertising_cost, sales, color=['green', 'blue', 'red', 'purple', 'orange'])
plt.xlabel('Advertising Cost (in thousands)')
plt.ylabel('Sales (in thousands)')
plt.title('Advertising Cost vs Sales')
plt.show()