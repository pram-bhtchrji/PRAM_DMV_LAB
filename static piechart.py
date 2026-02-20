import matplotlib.pyplot as plt

# Data
labels = ['Apples', 'Bananas', 'Cherries', 'Dates']
sizes = [30, 25, 20, 25]
colors = ['gold', 'lightcoral', 'lightskyblue', 'lightgreen']

# Create pie chart
plt.figure(figsize=(6,6))
plt.pie(
    sizes,
    labels=labels,
    colors=colors,
    autopct='%1.1f%%',   # Show percentage
    startangle=90        # Rotate chart
)

plt.title('Fruit Distribution')
plt.axis('equal')  # Equal aspect ratio ensures pie is circular

# Show chart
plt.show()
