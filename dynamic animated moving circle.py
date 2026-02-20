import matplotlib.pyplot as plt
import matplotlib.animation as animation

# --- User Inputs ---
num_circles = int(input("Enter number of circles: "))
radius = float(input("Enter radius of the circle(s): "))
speed = float(input("Enter speed (e.g., 0.1 for slow, 0.5 for fast): "))
direction = input("Enter direction ('right' or 'left'): ").strip().lower()

# --- Setup figure ---
fig, ax = plt.subplots()
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.set_aspect('equal')

# --- Create circles ---
circles = []
y_positions = [2 + i*(6/(num_circles-1)) if num_circles > 1 else 5 for i in range(num_circles)]
for y in y_positions:
    circle = plt.Circle((0, y), radius, color='blue')
    ax.add_patch(circle)
    circles.append(circle)

# --- Animation function ---
def animate(frame):
    for i, circle in enumerate(circles):
        if direction == 'right':
            x = (frame * speed + i*0.5) % 10
        elif direction == 'left':
            x = (10 - (frame * speed + i*0.5) % 10)
        else:
            x = (frame * speed + i*0.5) % 10  # default right
        circle.center = (x, circle.center[1])
    return circles

# --- Create animation ---
ani = animation.FuncAnimation(fig, animate, frames=500, interval=50, blit=True)

plt.title("Dynamic Animated Moving Circle(s)")
plt.show()
