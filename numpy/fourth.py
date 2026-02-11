import numpy as np
sales_2023=np.array([[120,150],[200,180]])
sales_2024=np.array([[130,160],[210,190]])
total_sales=sales_2023+sales_2024
print("Total Sales for 2023 and 2024:\n", total_sales)
total_increase=total_sales - sales_2023
print("Increase in Sales from 2023 to 2024:\n", total_increase)