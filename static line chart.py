import matplotlib.pyplot as plt

# Sample static data
x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 30, 25]

plt.plot(x, y, marker='o', linestyle='-', color='blue')
plt.title("Static Line Chart")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)

plt.show()
