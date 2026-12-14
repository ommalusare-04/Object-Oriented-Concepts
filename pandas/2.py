import pandas as pd
# marks=pd.Series([78,82,72,86])
# print(marks)

# Create series with customer indexes
marks=pd.Series([78,82,72,86],
                index=["Neha","Rohit","Swara","Reva"]
)
print(marks)