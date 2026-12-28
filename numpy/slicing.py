# Syntax:
# array[start:stop:step]
# - start = Starting index (included)
# - stop = Ending index (excluded)
# - step = How many positions to skip

# NumPy allows us to perform 
# mathematical operations directly on arrays without using loops.
a = np.array([10, 20, 30, 40, 50, 60])

print(a[1:4])
print(a[:3])
print(a[::2])
print(a[::-1])