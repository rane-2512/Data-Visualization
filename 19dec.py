# Histogram - Product price distribution
plt.hist(
    df["Price"],
    bins=6,
    color="orange",
    edgecolor="green"
)
plt.title("Distribution of Product Price")
plt.xlabel("Product Price")
plt.ylabel("No. of Products")
plt.show()


plt.plot(
df["OrderID"],
df["Revenue"],
color="orange",
marker="*"
)
plt.title("Revenue across orders")
plt.xlabel("OrderID")
plt.ylabel("Revenue")
plt.grid(False)
plt.show()

# Scatter plot - Quantity vs Revenue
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
