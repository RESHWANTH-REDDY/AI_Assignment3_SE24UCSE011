import random
from ugv_static import dijkstra_grid, generate_grid, SIZE

def add_dynamic_obstacle(grid):
    x = random.randint(0, SIZE-1)
    y = random.randint(0, SIZE-1)
    grid[x][y] = 1

if __name__ == "__main__":
    grid = generate_grid(0.1)

    start = (0, 0)
    goal = (SIZE-1, SIZE-1)

    current = start

    while current != goal:
        path = dijkstra_grid(grid, current, goal)

        if len(path) < 2:
            print("No path available!")
            break

        next_step = path[1]
        current = next_step

        add_dynamic_obstacle(grid)

        print("Moving to:", current)
