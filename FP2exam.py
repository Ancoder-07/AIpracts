import tkinter as tk
import heapq
import time

CELL_SIZE = 40

# ---------------- A* LOGIC ---------------- #
class Cell:
    def __init__(self, x, y, parent=None):
        self.x = x
        self.y = y
        self.parent = parent
        self.g = 0
        self.h = 0
        self.f = 0

    def __lt__(self, other):
        return self.f < other.f

def heuristic(a, b):
    return abs(a.x - b.x) + abs(a.y - b.y)

def is_valid(maze, x, y):
    rows, cols = len(maze), len(maze[0])
    return 0 <= x < rows and 0 <= y < cols and maze[x][y] == 0

def build_path(cell):
    path = []
    while cell:
        path.append((cell.x, cell.y))
        cell = cell.parent
    return path[::-1]

# ---------------- UI ---------------- #
class App:
    def __init__(self, root):
        self.root = root
        self.root.title("A* Pathfinding")

        self.maze = [
            [0,0,0,1,0],
            [1,1,0,1,0],
            [0,0,0,0,0],
            [0,1,1,1,1],
            [0,0,0,0,0]
        ]

        self.start = (0,0)
        self.goal = (4,4)

        self.canvas = tk.Canvas(root,
                                width=5*CELL_SIZE,
                                height=5*CELL_SIZE)
        self.canvas.pack()

        # TEXT BOX FOR LOGS
        self.log_box = tk.Text(root, height=10, width=50)
        self.log_box.pack()

        btn = tk.Button(root, text="Run A*", command=self.run)
        btn.pack(pady=10)

        self.draw_grid()

    def log(self, text):
        print(text)  # terminal
        self.log_box.insert(tk.END, text + "\n")
        self.log_box.see(tk.END)

    def draw_grid(self):
        for i in range(len(self.maze)):
            for j in range(len(self.maze[0])):
                self.draw_cell(i, j, self.get_color(i, j))

    def get_color(self, i, j):
        if self.maze[i][j] == 1:
            return "black"
        if (i, j) == self.start:
            return "green"
        if (i, j) == self.goal:
            return "red"
        return "white"

    def draw_cell(self, x, y, color):
        x1 = y * CELL_SIZE
        y1 = x * CELL_SIZE
        x2 = x1 + CELL_SIZE
        y2 = y1 + CELL_SIZE

        self.canvas.create_rectangle(x1, y1, x2, y2,
                                     fill=color, outline="gray")
        self.root.update()

    def run(self):
        self.log("Starting A* Search...\n")

        open_list = []
        closed = set()

        start_cell = Cell(*self.start)
        goal_cell = Cell(*self.goal)

        start_cell.h = heuristic(start_cell, goal_cell)
        start_cell.f = start_cell.h

        heapq.heappush(open_list, start_cell)

        directions = [(0,1),(1,0),(0,-1),(-1,0)]
        step = 1

        while open_list:
            current = heapq.heappop(open_list)

            self.log(f"\nStep {step}")
            self.log(f"Current: ({current.x},{current.y}) | g={current.g}, h={current.h}, f={current.f}")
            step += 1

            if (current.x, current.y) == self.goal:
                self.log("\nGoal Reached!")
                path = build_path(current)

                for x, y in path:
                    self.draw_cell(x, y, "yellow")
                    time.sleep(0.1)

                return

            closed.add((current.x, current.y))

            for dx, dy in directions:
                nx, ny = current.x + dx, current.y + dy

                if is_valid(self.maze, nx, ny) and (nx, ny) not in closed:
                    neighbour = Cell(nx, ny, current)
                    neighbour.g = current.g + 1
                    neighbour.h = heuristic(neighbour, goal_cell)
                    neighbour.f = neighbour.g + neighbour.h

                    heapq.heappush(open_list, neighbour)

                    self.log(f"  -> ({nx},{ny}) g={neighbour.g}, h={neighbour.h}, f={neighbour.f}")

                    if (nx, ny) != self.goal:
                        self.draw_cell(nx, ny, "blue")

                    time.sleep(0.05)

        self.log("No Path Found")


# ---------------- MAIN ---------------- #
root = tk.Tk()
app = App(root)
root.mainloop()