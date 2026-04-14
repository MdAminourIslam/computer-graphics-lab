from matplotlib import pyplot as plt

def DDA(x0, y0, x1, y1):
    dx = abs(x1 - x0)
    dy = abs(y1 - y0)

    steps = int(max(dx, dy))

    xinc = (x1 - x0) / steps
    yinc = (y1 - y0) / steps

    x = float(x0)
    y = float(y0)

    x_coordinates = []
    y_coordinates = []

    for _ in range(steps + 1):
        x_coordinates.append(x)
        y_coordinates.append(y)
        x += xinc
        y += yinc

    plt.plot(x_coordinates, y_coordinates, marker="o", markersize=10)
    plt.show()

x0, y0 = map(int, input("Enter x0 y0: ").split())
x1, y1 = map(int, input("Enter x1 y1: ").split())

DDA(x0, y0, x1, y1)
