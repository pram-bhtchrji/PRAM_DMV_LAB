import matplotlib.pyplot as plt
import numpy as np

# User input for layout
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

x = np.linspace(0, 10, 100)

plt.figure(figsize=(8, 6))

total_plots = rows * cols

for i in range(1, total_plots + 1):
    plt.subplot(rows, cols, i)
    
    print(f"\nFor subplot {i}:")
    print("1. Sine")
    print("2. Cosine")
    print("3. Tangent")
    print("4. X^2")
    
    choice = int(input("Choose plot type (1-4): "))
    
    if choice == 1:
        plt.plot(x, np.sin(x))
        plt.title("Sine Wave")
    elif choice == 2:
        plt.plot(x, np.cos(x), 'r')
        plt.title("Cosine Wave")
    elif choice == 3:
        plt.plot(x, np.tan(x), 'g')
        plt.title("Tangent Wave")
    elif choice == 4:
        plt.plot(x, x**2, 'm')
        plt.title("X Squared")
    else:
        plt.text(0.5, 0.5, "Invalid Choice", ha='center')

plt.tight_layout()
plt.show()
