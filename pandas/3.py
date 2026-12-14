import pandas as pd
marks=pd.Series([78,82,72,86])
# print(marks)
marks=pd.Series([78,82,72,86],
                index=["Neha","Rohit","Swara","Reva"]
)
print(marks)

# series operation
print(marks["Neha"])

# series operation on 1D array

print(marks.mean())
print(marks.max())
print(marks.min())
print(marks.sum())