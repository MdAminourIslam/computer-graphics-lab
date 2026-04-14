import matplotlib.pyplot as plt

x = list(map(int, input().split()))
y = list(map(int, input().split()))

plt.plot(x, y, color='red', linewidth=2)
plt.title("Line using Matplotlib")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.show()