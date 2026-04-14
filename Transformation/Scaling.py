import matplotlib.pyplot as plt

def scaling(points, sx, sy):
    new_points = []
    for p in points:
        x = p[0] * sx
        y = p[1] * sy
        new_points.append([x, y])
    return new_points

n = int(input("How many points? : "))

points = []
print("Enter points (x y):")
for i in range(n):
    x, y = map(float, input(f"Point {i+1}: ").split())
    points.append([x, y])

points.append(points[0])

sx = float(input("Enter sx: "))
sy = float(input("Enter sy: "))

scaled = scaling(points, sx, sy)

ox = [p[0] for p in points]
oy = [p[1] for p in points]
nx = [p[0] for p in scaled]
ny = [p[1] for p in scaled]

plt.plot(ox, oy, color = 'r', label = 'origial', marker = 'o')
for i in range(n):
    plt.text(ox[i], oy[i], chr(97 + i), fontsize=12, color='r', ha='right', va='bottom')
plt.plot(nx, ny, color = 'black', label='Scaled', marker='o')
for i in range(n):
    plt.text(nx[i], ny[i], chr(97 + i) + "'", fontsize=12, color='b', ha='left', va='top')

plt.legend()
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.show()
