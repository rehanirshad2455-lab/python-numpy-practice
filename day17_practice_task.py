import numpy as np
arr = np.arange(1,13).reshape(3,4)
column_mean = arr.mean(axis=0)
centred = arr - column_mean
print("Mean of every column :",column_mean)
print("Centred array :\n",centred)
print("Mean after centring:", centred.mean(axis=0)) 