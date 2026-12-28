import numpy as np
# 1. Filtering using conditions
# Example: Find numbers greater than 30.

a = np.array([10, 20, 30, 40, 50, 60])
# result=a[a>30]
# print(result)


print(a[a < 40])
print(a[a == 30])
print(a[a != 30])
print(a[a >= 40])
print(a[(a>30) & (a<50)])