import heapq
# Node class to represent each cell in the maze
class Cell:
    def __init__(self, x, y, parent=None):
        self.x = x
        self.y = y
        self.parent = parent
        self.g = 0  # Cost from start to current node
        self.h = 0  # Heuristic cost from current node to goal
        self.f = 0  # Total cost
    # For priority queue comparison (min-heap based on f value)
    def __lt__(self, other):
        return self.f < other.f
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
# Manhattan Distance heuristic
def heuristic(cell, goal):
    return abs(cell.x - goal.x) + abs(cell.y - goal.y)
# Check if a position is valid (within bounds and not a wall)
def is_valid(maze, x, y):
    rows = len(maze)
    cols = len(maze[0])
    return 0 <= x < rows and 0 <= y < cols and maze[x][y] == 0

# Reconstruct path from goal to start using parent links
def build_path(cell):
    path = []
    while cell is not None:
        path.append((cell.x, cell.y))
        cell = cell.parent
    path.reverse()
    return path
# A* Search Algorithm
def a_star(maze, start, goal):
    open_list = []
    closed_set = set()

    start_cell = Cell(start[0], start[1])
    goal_cell = Cell(goal[0], goal[1])
    start_cell.h = heuristic(start_cell, goal_cell)
    start_cell.f = start_cell.h
    heapq.heappush(open_list, start_cell)
    # Directions: Right, Down, Left, Up
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    step = 1
    while open_list:
        # Pick node with lowest f(n)
        current = heapq.heappop(open_list)
        print(f"\n{'---'*10}")
        print(f"Step {step}")
        print(f"Current Node: ({current.x}, {current.y})")
        print(f"g = {current.g}, h = {current.h}, f = {current.f}")
        step += 1
        # Goal check
        if current.x == goal_cell.x and current.y == goal_cell.y:
            print("\n✅ Goal Reached!")
            return build_path(current)
        closed_set.add((current.x, current.y))
        print("Neighbours:")
        for dx, dy in directions:
            nx, ny = current.x + dx, current.y + dy
            if is_valid(maze, nx, ny) and (nx, ny) not in closed_set:
                neighbour = Cell(nx, ny, parent=current)
                neighbour.g = current.g + 1
                neighbour.h = heuristic(neighbour, goal_cell)
                neighbour.f = neighbour.g + neighbour.h
                heapq.heappush(open_list, neighbour)
                print(f"  -> ({nx}, {ny}) added | g={neighbour.g}, h={neighbour.h}, f={neighbour.f}")
    print("\n❌ No Path Found")
    return None
# Display maze with path marked
def display_maze(maze, path):
    path_set = set(path)
    print("\nMaze with Path ('*' marks the path):\n")
    for i in range(len(maze)):
        row = ""
        for j in range(len(maze[i])):
            if (i, j) in path_set:
                row += "* "
            elif maze[i][j] == 1:
                row += "# "
            else:
                row += ". "
        print(row)
# ---- Main ----
if __name__ == "__main__":
    # 0 = open path, 1 = wall
    maze = [
        [0, 0, 0, 1, 0],
        [1, 1, 0, 1, 0],
        [0, 0, 0, 0, 0],
        [0, 1, 1, 1, 1],
        [0, 0, 0, 0, 0] ]
    start = (0, 0)
    goal  = (4, 4)
    print("A* Maze Pathfinding")
    print(f"Start: {start}")
    print(f"Goal : {goal}")
    path = a_star(maze, start, goal)
    if path:
        print("\n✅ Final Path:")
        print(" -> ".join(str(p) for p in path))
        display_maze(maze, path)
    else:
        print("No path exists between start and goal.")
