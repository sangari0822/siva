import numpy as np
a = np.array([1,2,3])
b = np.array(["a","B","c"])
results = np.hstack((a,b))
print("Array A:", a)
print("Array B:", b)
print("Horizontal Array :", results)
print("results.dtype")