import matplotlib.pyplot as plt

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May']
sales = [20000, 25000, 30000, 28000, 35000]

plt.plot(months, sales, marker='o')
plt.xlabel('Months')
plt.ylabel('Sales (in thousands)')
plt.title('Monthly Sales')
plt.grid(True)
plt.show()