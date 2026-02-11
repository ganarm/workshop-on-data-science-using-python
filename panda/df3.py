import pandas as pd

data = {
    'Department': ['Sales', 'Sales', 'HR', 'HR', 'IT', 'IT'],
    'Employee': ['Amit', 'Neha', 'Rohit', 'Priya', 'Suresh', 'Anita'],
    'Salary': [30000, 35000, 28000, 32000, 40000, 45000]
}

df = pd.DataFrame(data)

grouped = df.groupby('Department')

for dept, group in grouped:
    print(f"\nDepartment: {dept}")
    print(group)

grouped1 = df.groupby('Department')['Salary'].mean()
print("\nAverage Salary by Department:\n", grouped1)
print("\nAverage Salary by Department:\n", grouped1.reset_index())