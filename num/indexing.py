import numpy as np

# 1D Array
arr_1d = np.array([10, 20, 30, 40, 50])
print(arr_1d[0])    # Output: 10 (first element)
print(arr_1d[-1])   # Output: 50 (last element)

# 2D Array (Matrix)
arr_2d = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])
print(arr_2d[1, 2]) # Output: 6 (row 1, column 2)
