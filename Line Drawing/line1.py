import matplotlib.pyplot as plt

def draw_line(p1, p2, num_points=10):
    """
    Plots a line from p1 to p2, calculating and showing
    a specified number of intermediate points.
    
    Assumes x1 < x2.
    """
    x1, y1 = p1
    x2, y2 = p2
    
    # 1. Calculate the slope (m)
    m = (y2 - y1) / (x2 - x1)
    
    # 2. Calculate the y-intercept (c)
    c = y1 - m * x1
    
    print(f"The line equation is: y = {m:.2f}x + {c:.2f}")
    
    
        
    # Calculate the size of each step between points
    step = (x2 - x1) / (num_points - 1)
    
    # Create the list of x-values
    x_values = [x1 + i * step for i in range(num_points)]
    
    # 4. Calculate corresponding y-values using y = mx + c
    # We must use the formula for all intermediate points
    y_values = [m * x + c for x in x_values]

    # --- Print the points to the console ---
    print(f"\nShowing {num_points} calculated points:")
    for i in range(num_points):
        print(f"  Point {i+1}: (x={x_values[i]:.2f}, y={y_values[i]:.2f})")

    # --- Plotting ---
    # This will now plot all the intermediate points
    # and connect them with a line.
    plt.plot(x_values, 
             y_values, 
             marker='o',         # Use 'o' to mark each point
             linestyle='--',    # Use a dashed line to connect them
             color='blue', 
             label=f"Line with {num_points} points")
    
    # Highlight the start and end points
    plt.text(x1, y1, f' P1({x1},{y1})', fontsize=9, ha='left')
    plt.text(x2, y2, f' P2({x2},{y2})', fontsize=9, ha='left')

    plt.title(f'Line with {num_points} Intermediate Points')
    plt.xlabel('X-axis')
    plt.ylabel('Y-axis')
    plt.grid(True)
    plt.legend()
    plt.show()

print("--- Plotting Example 1 ---")
p1 = (20, 10)
p2 = (30, 18)
draw_line(p1, p2)

