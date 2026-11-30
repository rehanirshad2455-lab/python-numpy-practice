import numpy as np

array = np.arange(20).reshape(4, 5)
print(array)
# first row 
print("First row : ", array[0]) 
# last column
print("last column : " ,array[:, -1])
# 1-2 rows and 1-2 columns
print("1-2 rows and 1-2 columns : \n" , array[1:3 , 1:3])

# aggregation on axis
col_sum = np.sum(array, axis=0)
print("Sum of each column:", col_sum)
print("Shape:", col_sum.shape)
# max of all rows
rows_max = np.max(array, axis=1)
print("Sum of each column:", rows_max)
print("Shape:", rows_max.shape)

