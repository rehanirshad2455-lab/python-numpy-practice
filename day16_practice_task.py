import numpy as np

a = np.arange(1 , 13).reshape(3,4)
row_sum = np.sum(a , axis = 1)
col_sum = np.sum(a, axis = 0)
print("Sum of rows = ", row_sum)
print("Sum of column = " , col_sum)
