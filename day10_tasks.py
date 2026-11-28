import numpy as np
original_array = np.array([[1,2,3,4,5],[11,12,13,14,15]])
new_array = np.array([6,7,8,9,10])
with_new_col = np.vstack((original_array , new_array))
print("with new array :\n ",with_new_col)

#deletion of any element by its index number
arr = np.array([1,2,6,8,9,8,7])
deleted = np.delete(arr , 2)
print("Array after deletion : \n",deleted)




