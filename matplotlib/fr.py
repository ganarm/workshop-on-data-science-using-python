import matplotlib.pyplot as plt
products = ['Product A', 'Product B', 'Product C']
sales = [40, 35, 25]
plt.pie(sales, labels=products, autopct='%1.1f%%', colors=['lightcoral', 'lightskyblue', 'lightgreen'])
plt.title('Sales Distribution among Products')
plt.show()