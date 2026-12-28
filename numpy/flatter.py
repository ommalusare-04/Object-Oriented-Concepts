# flatten() – Convert into 1D array
# It converts a multidimensional array into a one-dimensional array.
import numpy as np
a=np.array([
    [12,34,56],
    [35,78,64]
])
print(a)

b=a.flatten()
print(b)

# 4. transpose() – Convert rows into columns
a = np.array([[10, 20, 30],
              [40, 50, 60]])

print(a.transpose())