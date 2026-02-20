import matplotlib.pyplot as plt

# Sample static data
data = [12, 15, 14, 10, 18, 20, 22, 19, 17, 16, 14, 13, 21, 23, 25]

plt.hist(data, bins=5, color='skyblue', edgecolor='black')
plt.title("Static Histogram")
plt.xlabel("Values")
plt.ylabel("Frequency")
plt.grid(axis='y')

plt.show()
