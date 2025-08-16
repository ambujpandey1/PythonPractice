import matplotlib.pyplot as plt

# Create a circle with center at (0, 0) and radius 1
circle = plt.Circle((0, 0), 1, color='red', fill=True)

# Create a figure and axis
fig, ax = plt.subplots()

# Add the circle to the axis
ax.add_patch(circle)

# Set axis limits for better visualization
ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-1.5, 1.5)

# Display the plot
plt.axis('equal')  # Set equal aspect ratio to ensure the circle looks like a circle
plt.grid(True)     # Show grid for reference (optional)
plt.show()
