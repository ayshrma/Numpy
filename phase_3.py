import numpy as np
import matplotlib.pyplot as plt


# Data structure : [resturant_id, 2021, 2022, 2023, 2024]

sales_data = np.array([
    [1, 15000, 18000, 22000, 25000],
    [2, 12000, 14000, 16000, 19000],
    [3, 20000, 23000, 26000, 30000],
    [4, 18000, 21000, 24000, 27000, ],
    [5, 16000,  18500, 20500, 23000]
])


cropped = sales_data[0:3]
#  - axis=0 → Works vertically (column-wise).
# - axis=1 → Works horizontally (row-wise).
# print the sumof the values columnwise 
# print(np.sum(sales_data, axis = 0))

# print the sumof the values rowwise 
print(np.sum(sales_data[:, 1:], axis = 0))

# Note sales_data[rowstarting : End, Columnstarting : End]

# total sales per year

