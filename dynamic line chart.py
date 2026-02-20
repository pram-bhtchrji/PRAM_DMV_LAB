import matplotlib.pyplot as plt

# Number of data points
n = int(input("Enter number of data points: "))

x = []
y = []

print("Enter X and Y values:")

for i in range(n):
    x_val = float(input(f"Enter X value {i+1}: "))
    y_val = float(input(f"Enter Y value {i+1}: "))
    x.append(x_val)
    y.append(y_val)

plt.plot(x, y, marker='o', linestyle='-', color='green')
plt.title("Dynamic Line Chart (User Input)")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)

plt.show()
