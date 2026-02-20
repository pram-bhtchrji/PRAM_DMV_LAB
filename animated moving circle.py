import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np

# Create figure and axis
fig, ax = plt.subplots()
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.set_aspect('equal')

# Create a circle
circle_radius = 0.5
circle = plt.Circle((0, 5), circle_radius, color='blue')
ax.add_patch(circle)

# Animation function
def animate(frame):
    # Move circle along x-axis
    x = frame * 0.1  # speed
    y = 5  # constant y
    circle.center = (x % 10, y)  # wrap around after reaching edge
    return circle,

# Create animation
ani = animation.FuncAnimation(fig, animate, frames=200, interval=50, blit=True)

plt.title("Animated Moving Circle")
plt.show()
