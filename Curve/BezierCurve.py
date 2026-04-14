import matplotlib.pyplot as plt

# Control points
x0, y0 = 1, 1
x1, y1 = 2, 4
x2, y2 = 4, 4
x3, y3 = 5, 1

X = []
Y = []

t = 0.0
while t <= 1.0:
    x = (1-t)**3 * x0 + 3*t*(1-t)**2 * x1 + 3*t*t*(1-t) * x2 + t**3 * x3
    y = (1-t)**3 * y0 + 3*t*(1-t)**2 * y1 + 3*t*t*(1-t) * y2 + t**3 * y3

    X.append(x)
    Y.append(y)
    t += 0.01

# Draw curve
plt.plot(X, Y)

# Draw control points
plt.scatter([x0, x1, x2, x3], [y0, y1, y2, y3])

plt.grid()
plt.title("Bezier Curve (Without NumPy)")
plt.show()
