import matplotlib.pyplot as plt

# Sample data
x = [1, 2, 3, 4, 5, 6]
y = [10, 15, 13, 17, 20, 25]

# Create scatter plot
plt.figure(figsize=(6,4))
plt.scatter(x, y, color='blue', marker='o')

# Add title and labels
plt.title("Static Scatter Plot")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")

# Show grid (optional)
plt.grid(True)

# Display plot
plt.show()
