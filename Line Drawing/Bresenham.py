# Bresenham Line Drawing Algorithm
import matplotlib.pyplot as plt

def bresenham_line(x1, y1, x2, y2):
    points = []

    dx = x2 - x1
    dy = y2 - y1

    p = 2 * dy - dx  # Initial decision parameter
    x, y = x1, y1

    print("Step-by-step Bresenham Line Drawing Algorithm\n")
    print(f"{'Step':<5}{'x':<5}{'y':<5}{'p(k)':<10}{'Decision':<12}{'Next p(k+1)':<15}{'New (x,y)':<10}")
    print("-" * 70)

    for k in range(dx + 1):
        # Print current step
        if p < 0:
            decision = "E"
            p_next = p + 2 * dy
            x_next = x + 1
            y_next = y
        else:
            decision = "NE"
            p_next = p + 2 * (dy - dx)
            x_next = x + 1
            y_next = y + 1

        print(f"{k:<5}{x:<5}{y:<5}{p:<10}{decision:<12}{p_next:<15}({x_next},{y_next})")
        points.append((x, y))

        # Move to next point
        x, y, p = x_next, y_next, p_next

    return points


# Example points
x1, y1 = 20, 10
x2, y2 = 30, 18

# Run Bresenham algorithm
points = bresenham_line(x1, y1, x2, y2)

# Extract x, y for plotting
x_vals = [p[0] for p in points]
y_vals = [p[1] for p in points]


# print(x_vals)
# print(y_vals)
  

# Plot using matplotlib
# plt.figure(figsize=(6,6))
plt.plot(x_vals, y_vals, marker='o', color='r', markersize=8)
plt.scatter([x1, x2], [y1, y2], color='red', label='Endpoints')
plt.title("Bresenham Line Drawing Algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.legend()
plt.show()

