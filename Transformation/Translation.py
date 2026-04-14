import matplotlib.pyplot as plt

def translation(points, tx, ty):
    new_points = []
    for p in points:
        x = p[0] + tx
        y = p[1] + ty
        new_points.append([x, y])
    return new_points


n = int(input("How many points? : "))

points = []
print("Enter points (x y):")
for i in range(n):
    x, y = map(float, input(f"Point {i+1}: ").split())
    points.append([x, y])

points.append(points[0])

tx = float(input("Enter Tx: "))
ty = float(input("Enter Ty: "))

# Translation
translated = translation(points, tx, ty)

# Separate x, y for plotting
ox = []
oy = []
nx = []
ny = []

for p in points:
    ox.append(p[0])
    oy.append(p[1])

for p in translated:
    nx.append(p[0])
    ny.append(p[1])

plt.plot(ox, oy, color = 'r', label = 'origial', marker = 'o')
for i in range(n):
    plt.text(ox[i], oy[i], chr(97 + i), fontsize=12, color='r', ha='right', va='bottom')
plt.plot(nx, ny, color = 'black', label='Shifted', marker='o')
for i in range(n):
    plt.text(nx[i], ny[i], chr(97 + i) + "'", fontsize=12, color='b', ha='left', va='top')

plt.legend()
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.show()
