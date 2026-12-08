#Sales Analysis
import numpy as np
sales=np.array([
    [100,120,340,160,135],
    [141,152,153,163,110],
    [132,156,164,152,105]
])
print(sales)

# total sales per priduct
products=np.array(["Laptop","Mouse","Headphones","Mouse","Laptop stand",])
total_sales=sales.sum(axis=0)
print(total_sales)

# Average sales  per day
daily_avg=sales.mean(axis=0)
print(daily_avg)

# Best Selling product
print(products[np.argmax(total_sales)])


# 