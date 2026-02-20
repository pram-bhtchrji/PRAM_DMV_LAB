import matplotlib.pyplot as plt

# Number of data points
n = int(input("Enter number of data points: "))

x = []
y = []

print("Enter X and Y values:")

for i in range(n):
    x_val = float(input("Enter X value {i+1}: "))
    y_val = float(input("Enter Y value {i+1}: "))
    x.append(x_val)
    y.append(y_val)

# Optional: Custom color and size
color = input("Enter color for points (e.g., red, blue, green): ")
size = int(input("Enter size of points (e.g., 50, 100): "))

plt.scatter(x, y, c=color, s=size)
plt.title("Dynamic Scatter Plot (User Input)")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)

plt.show()

