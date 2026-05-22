import matplotlib.pyplot as plt

def midpoint_circle(radius, xc=0, yc=0):
    x = 0
    y = radius
    p = 1 - radius   # Initial decision parameter

    points = []

    while x <= y:
        # Plot the 8 symmetric points
        points.extend([
            (xc + x, yc + y),
            (xc - x, yc + y),
            (xc + x, yc - y),
            (xc - x, yc - y),
            (xc + y, yc + x),
            (xc - y, yc + x),
            (xc + y, yc - x),
            (xc - y, yc - x),
        ])

        x += 1
        if p < 0:
            p += 2 * x + 1
        else:
            y -= 1
            p += 2 * (x - y) + 1

    return points


# Example usage
radius = 20
xc, yc = 0, 0
circle_points = midpoint_circle(radius, xc, yc)

# Plot the circle
x_vals, y_vals = zip(*circle_points)
plt.scatter(x_vals, y_vals, color="blue", s=10)
plt.gca().set_aspect('equal', adjustable='box')
plt.title(f"Midpoint Circle Algorithm (r={radius})")
plt.show()
