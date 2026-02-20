import matplotlib.pyplot as plt

# Sample data
x = [1, 2, 3, 4, 5]
y = [10, 15, 13, 17, 20]

# Create line plot
plt.plot(x, y, marker='o', linestyle='-', color='blue')

# Add labels and title
plt.xlabel("X Axis")
plt.ylabel("Y Axis")
plt.title(" Static Line Graph")

# Show grid
plt.grid(True)

# Display the graph
plt.show()