import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 100)

plt.figure(figsize=(8, 6))

# Subplot 1
plt.subplot(2, 2, 1)
plt.plot(x, np.sin(x))
plt.title("Sine Wave")

# Subplot 2
plt.subplot(2, 2, 2)
plt.plot(x, np.cos(x), 'r')
plt.title("Cosine Wave")

# Subplot 3
plt.subplot(2, 2, 3)
plt.plot(x, np.tan(x), 'g')
plt.title("Tangent Wave")

# Subplot 4
plt.subplot(2, 2, 4)
plt.plot(x, x**2, 'm')
plt.title("X Squared")

plt.tight_layout()
plt.show()
