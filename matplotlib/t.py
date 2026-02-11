import matplotlib.pyplot as plt
departments = ['Sales', 'HR', 'IT']
revenue = [50000, 30000, 70000]

plt.bar(departments, revenue, color=['cyan', 'magenta', 'yellow'])
plt.xlabel('Departments')
plt.ylabel('Revenue (in USD)')
plt.title('Department-wise Revenue')
plt.show()