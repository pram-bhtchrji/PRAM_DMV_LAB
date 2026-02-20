import matplotlib.pyplot as plt

# Take number of categories
n = int(input("Enter the number of categories: "))

labels = []
sizes = []

# Take user input for each category
for i in range(n):
    label = input(f"Enter label for category {i+1}: ")
    value = float(input(f"Enter value for {label}: "))
    
    labels.append(label)
    sizes.append(value)

# Create pie chart
plt.figure(figsize=(6,6))
plt.pie(
    sizes,
    labels=labels,
    autopct='%1.1f%%',
    startangle=90
)

plt.title("Dynamic Pie Chart")
plt.axis('equal')  # Ensures circle shape

plt.show()
