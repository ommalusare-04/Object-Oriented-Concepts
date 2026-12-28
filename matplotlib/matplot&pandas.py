import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("matplotlib/sales.csv")

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["Price"]

print(df)

# Category-wise revenue
cat_revenue = df.groupby("Category")["Revenue"].sum()

print(cat_revenue)

# Bar chart
cat_revenue.plot(
    kind="bar",
    color="skyblue",
    edgecolor="black"
)

plt.title("Category Wise Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.xticks(rotation=30)

plt.show()

#
# pie chart

# Category-wise quantity sold
cat_qty = df.groupby("Category")["Quantity"].sum()

print(cat_qty)

# Pie chart
plt.pie(
    cat_qty,
    labels=cat_qty.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Category Wise Quantity Sold")
plt.show()


# histogram
plt.hist(
    df["Price"],
    bins=6,
    color="orange",
    edgecolor="green"
)
plt.title("Distribution of product price")
plt.xlabel("product price")
plt.ylabel("NO of Products")
plt.show()

# scatter plot
plt.scatter(
    df["Quantity"],
    df["Revenue"],
    color="green",
    s=80
)
plt.title("Quantity vs Revenue")
plt.xlabel("Quantity")
plt.ylabel("Revenue")
plt.grid(True)
plt.show()

# line plot
plt.plot(
    df["OrderID"],
    df["Revenue"],
    color="skyblue",
    marker="*",
)
plt.title("revenue across orders")
plt.xlabel("OrderID")
plt.ylabel("Revenue")
plt.grid(False)
plt.show()


