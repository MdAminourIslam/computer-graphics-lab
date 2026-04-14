import matplotlib.pyplot as plt

# Define the clipping window coordinates
xmin, ymin = map(int, input("Enter the bottom-left coordinates (xmin, ymin): ").split())
xmax, ymax = map(int, input("Enter the top-right coordinates (xmax, ymax): ").split())

# Cohen-Sutherland region codes
INSIDE = 0  # 0000
LEFT = 1    # 0001
RIGHT = 2   # 0010
BOTTOM = 4  # 0100
TOP = 8     # 1000

# Function to compute the region code for a point (x, y)
def compute_region_code(x, y, xmin, ymin, xmax, ymax):
    code = INSIDE
    if x < xmin:  # to the left of the window
        code |= LEFT
    elif x > xmax:  # to the right of the window
        code |= RIGHT
    if y < ymin:  # below the window
        code |= BOTTOM
    elif y > ymax:  # above the window
        code |= TOP
    return code

# Cohen-Sutherland line clipping algorithm
def cohen_sutherland_clip(x1, y1, x2, y2, xmin, ymin, xmax, ymax):
    # Compute region codes for P1 and P2
    code1 = compute_region_code(x1, y1, xmin, ymin, xmax, ymax)
    code2 = compute_region_code(x2, y2, xmin, ymin, xmax, ymax)
    
    # Loop to process the line
    while True:
        if (code1 | code2) == 0:  # Trivially accept (both points inside)
            return [(x1, y1), (x2, y2)]
        elif (code1 & code2) != 0:  # Trivially reject (both points outside)
            return None
        else:
            # One point is inside, other is outside
            # Choose the point outside and clip it
            code_out = code1 if code1 != INSIDE else code2
            if code_out & TOP:
                x = x1 + (x2 - x1) * (ymax - y1) / (y2 - y1)
                y = ymax
            elif code_out & BOTTOM:
                x = x1 + (x2 - x1) * (ymin - y1) / (y2 - y1)
                y = ymin
            elif code_out & RIGHT:
                y = y1 + (y2 - y1) * (xmax - x1) / (x2 - x1)
                x = xmax
            elif code_out & LEFT:
                y = y1 + (y2 - y1) * (xmin - x1) / (x2 - x1)
                x = xmin

            # Update the point outside
            if code_out == code1:
                x1, y1 = x, y
                code1 = compute_region_code(x1, y1, xmin, ymin, xmax, ymax)
            else:
                x2, y2 = x, y
                code2 = compute_region_code(x2, y2, xmin, ymin, xmax, ymax)

# Take user input for the number of lines
n = int(input("Enter the number of lines to clip: "))

# List to store the lines (x1, y1, x2, y2)
lines = []

# Take input for each line's endpoints
for i in range(n):
    print(f"Enter the coordinates for Line {i+1}:")
    x1, y1 = map(int, input(f"  Enter the coordinates of the first point (x1, y1): ").split())
    x2, y2 = map(int, input(f"  Enter the coordinates of the second point (x2, y2): ").split())
    lines.append((x1, y1, x2, y2))

# Set up the plot
fig, ax = plt.subplots()

# Plot the clipping window
ax.plot([xmin, xmin, xmax, xmax, xmin], [ymin, ymax, ymax, ymin, ymin], 'b-', label='Clipping Window')

# Flag to handle the legend
original_line_legend = False
clipped_line_legend = False

# Loop through each line and apply the clipping
for (x1, y1, x2, y2) in lines:
    # Perform the clipping
    clipped_line = cohen_sutherland_clip(x1, y1, x2, y2, xmin, ymin, xmax, ymax)
    
    # Plot the original line, but only once in the legend
    ax.plot([x1, x2], [y1, y2], 'r-', label='Original Line' if not original_line_legend else "")
    original_line_legend = True

    # Plot the clipped line, but only once in the legend
    if clipped_line:
        ax.plot([clipped_line[0][0], clipped_line[1][0]], [clipped_line[0][1], clipped_line[1][1]], 'g-', label='Clipped Line' if not clipped_line_legend else "")
        clipped_line_legend = True
    else:
        ax.plot([x1, x2], [y1, y2], 'r--', label='Line Rejected')

# Labeling and showing the plot
ax.set_xlim([0, 12])
ax.set_ylim([0, 12])
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.legend()

plt.grid(True)
plt.show()
