from collections import deque

ROWS = 5
COLS = 6

# 0 = open cell, 1 = obstacle
grid = [
    [0, 0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0, 0],
    [0, 0, 0, 1, 0, 0],
    [0, 1, 0, 0, 0, 0],
    [0, 0, 0, 1, 1, 0]
]

start = (0, 0)
end = (4, 5)

def get_neighbors(node):
    row, col = node
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    neighbors = []

    for dr, dc in directions:
        nr, nc = row + dr, col + dc
        if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] == 0:
            neighbors.append((nr, nc))

    return neighbors

def bfs(start, end):
    queue = deque([start])
    visited = {start}
    parent = {}

    while queue:
        current = queue.popleft()

        if current == end:
            path = []
            while current != start:
                path.append(current)
                current = parent[current]
            path.append(start)
            path.reverse()
            return path, len(visited)

        for neighbor in get_neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    return None, len(visited)

def dfs(start, end):
    stack = [start]
    visited = {start}
    parent = {}

    while stack:
        current = stack.pop()

        if current == end:
            path = []
            while current != start:
                path.append(current)
                current = parent[current]
            path.append(start)
            path.reverse()
            return path, len(visited)

        for neighbor in get_neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                stack.append(neighbor)

    return None, len(visited)

def print_grid_with_path(path):
    for r in range(ROWS):
        row_display = []
        for c in range(COLS):
            cell = (r, c)

            if cell == start:
                row_display.append("S")
            elif cell == end:
                row_display.append("E")
            elif path and cell in path:
                row_display.append("*")
            elif grid[r][c] == 1:
                row_display.append("#")
            else:
                row_display.append(".")
        print(" ".join(row_display))

def main():
    bfs_path, bfs_visited = bfs(start, end)
    dfs_path, dfs_visited = dfs(start, end)

    print("BFS Results:")
    if bfs_path:
        print(f"Path: {bfs_path}")
        print(f"Path length: {len(bfs_path) - 1}")
    else:
        print("No path found.")
    print(f"Visited nodes: {bfs_visited}")

    print()

    print("DFS Results:")
    if dfs_path:
        print(f"Path: {dfs_path}")
        print(f"Path length: {len(dfs_path) - 1}")
    else:
        print("No path found.")
    print(f"Visited nodes: {dfs_visited}")

    print("\nGrid with BFS path:\n")
    print_grid_with_path(bfs_path)

if __name__ == "__main__":
    main()