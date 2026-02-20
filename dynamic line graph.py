import matplotlib.pyplot as plt

# Take user input
x_input = input("Enter X values (comma-separated): ")
y_input = input("Enter Y values (comma-separated): ")

# Convert input strings to lists of numbers
x = list(map(float, x_input.split(',')))
y = list(map(float, y_input.split(',')))

# Check if lengths match
if len(x) != len(y):
    print("Error: X and Y must have the same number of values.")
else:
    # Plot graph
    plt.plot(x, y, marker='o')
    plt.xlabel("X Axis")
    plt.ylabel("Y Axis")
    plt.title("Dynamic Line Graph (User Input)")
    plt.grid(True)
    plt.show()