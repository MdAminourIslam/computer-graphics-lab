import matplotlib.pyplot as plt
import math

def rotation_about_origin(points, angle_deg):
    angle = math.radians(angle_deg)
    new_points = []

    for p in points:
        x = p[0]
        y = p[1]

        # Rotation about origin (0,0)
        x_new = x * math.cos(angle) - y * math.sin(angle)
        y_new = x * math.sin(angle) + y * math.cos(angle)

        new_points.append([x_new, y_new])

    return new_points


# ===== USER INPUT =====
n = int(input("How many points? : "))

points = []
print("Enter points (x y):")
for i in range(n):
    x, y = map(float, input(f"Point {i+1}: ").split())
    points.append([x, y])

# Close the shape
points.append(points[0])

angle = float(input("Rotate angle (degree): "))

# Rotate
rotated = rotation_about_origin(points, angle)

# Separate X, Y
ox, oy, rx, ry = [], [], [], []

for p in points:
    ox.append(p[0])
    oy.append(p[1])

for p in rotated:
    rx.append(p[0])
    ry.append(p[1])

# Plot
plt.figure(figsize=(6,6))
plt.plot(ox, oy, marker='o', color='blue', label="Original Shape")
plt.plot(rx, ry, marker='o', color='red', label=f"Rotated by {angle}°")

# ---- LABELING ----
letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# Label original points
for i in range(len(points)):
    px = points[i][0]
    py = points[i][1]
    label = letters[i]               # A, B, C ...
    plt.text(px + 0.1, py + 0.1, label, color='blue')

# Label rotated points
for i in range(len(rotated)):
    px = rotated[i][0]
    py = rotated[i][1]
    label = letters[i] + "'"         # A', B', C' ...
    plt.text(px + 0.1, py + 0.1, label, color='red')

plt.axhline(0, color="black", linewidth=1)
plt.axvline(0, color="black", linewidth=1)
plt.grid(True)
plt.legend()
plt.title("Rotation About Origin (0,0)")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()
