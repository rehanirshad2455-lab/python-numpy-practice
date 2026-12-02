import numpy as np

vector1 = np.array([1, 2, 3,4,5])
vector2 = np.array([6,7,8,9,10])

print("vector multiplication : ", vector1 * vector2)
print("Vector addition : ", vector1 + vector2)

# dot product of vectors
print("Dot product of vectors : ", np.dot(vector1, vector2))
angle = np.arccos(np.dot(vector1, vector2) / (np.linalg.norm(vector1) * np.linalg.norm(vector2)))
print(angle)