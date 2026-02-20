import matplotlib.pyplot as plt

# Number of data points
n = int(input("Enter number of data values: "))

data = []

print("Enter the values:")

for i in range(n):
    value = float(input(f"Enter value {i+1}: "))
    data.append(value)

# Number of bins
bins = int(input("Enter number of bins: "))

plt.hist(data, bins=bins, color='lightgreen', edgecolor='black')
plt.title("Dynamic Histogram (User Input)")
plt.xlabel("Values")
plt.ylabel("Frequency")
plt.grid(axis='y')

plt.show()
