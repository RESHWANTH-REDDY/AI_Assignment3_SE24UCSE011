import heapq
import random

SIZE = 20

def generate_grid(density):
    grid = [[0 for _ in range(SIZE)] for _ in range(SIZE)]
    for i in range(SIZE):
        for j in range(SIZE):
            if random.random() < density:
                grid[i][j] = 1
    return grid

def neighbors(x, y):
    moves = [(1,0), (-1,0), (0,1), (0,-1)]
    return [(x+dx, y+dy) for dx,dy in moves]

def dijkstra_grid(grid, start, goal):
    pq = [(0, start)]
    visited = set()
    parent = {}

    while pq:
        cost, (x, y) = heapq.heappop(pq)

        if (x, y) == goal:
            break

        if (x, y) in visited:
            continue
        visited.add((x, y))

        for nx, ny in neighbors(x, y):
            if 0 <= nx < SIZE and 0 <= ny < SIZE:
                if grid[nx][ny] == 0:
                    heapq.heappush(pq, (cost + 1, (nx, ny)))
                    parent[(nx, ny)] = (x, y)

    path = []
    node = goal

    # ✅ FIX HERE
    if node not in parent:
        print("No path found!")
        return []

    while node in parent:
        path.append(node)
        node = parent[node]

    path.append(start)
    path.reverse()

    return path

if __name__ == "__main__":
    grid = generate_grid(0.1)  # 🔥 reduced density for reliability

    start = (0, 0)
    goal = (SIZE-1, SIZE-1)

    path = dijkstra_grid(grid, start, goal)

    print("Path:", path)
    print("Path length:", len(path))
