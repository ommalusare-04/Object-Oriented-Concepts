# These functions help us change the structure
#  of an array without changing its elements.

import numpy as np
a = np.array([10, 20, 30, 40, 50, 60])
b=a.reshape(2,3)
print(b)

# - Original array has 6 elements.
# - reshape(2, 3) creates 2 rows and 3 columns.
# - Total elements must remain the same.