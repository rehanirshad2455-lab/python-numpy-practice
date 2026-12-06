import numpy as np
a = np.array([1,2,3,4,5,6,7,8,9])

b = a[1:4].copy()
b[0] = 99
print("a : ", a)
print("b : ", b)