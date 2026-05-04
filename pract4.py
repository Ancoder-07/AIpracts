import tkinter as tk
import time
from collections import deque

CELL_SIZE = 60
NODE_R = 20

# ---------------- GRAPH LOGIC ---------------- #

def bfs(adj, n, start, callback):
    visit = [False] * (n + 1)
    queue = deque()
    order = []

    visit[start] = True
    queue.append(start)
    callback(start, "queued")

    while queue:
        node = queue.popleft()
        order.append(node)
        callback(node, "current")
        time.sleep(0.6)

        for nb in adj[node]:
            if not visit[nb]:
                visit[nb] = True
                queue.append(nb)
                callback(nb, "queued")

        callback(node, "visited")

    return order


def dfs(adj, n, start, callback):
    visit = [False] * (n + 1)
    stack = []
    order = []

    visit[start] = True
    stack.append(start)
    callback(start, "queued")

    while stack:
        node = stack.pop()
        order.append(node)
        callback(node, "current")
        time.sleep(0.6)

        for nb in reversed(adj[node]):
            if not visit[nb]:
                visit[nb] = True
                stack.append(nb)
                callback(nb, "queued")

        callback(node, "visited")

    return order


# ---------------- UI ---------------- #

class App:
    def __init__(self, root, adj, n, pos, algo, start):
        self.root = root
        self.root.title(f"{'BFS' if algo == 'bfs' else 'DFS'} Traversal")

        self.adj = adj
        self.n = n
        self.pos = pos          # {node: (x, y)} in canvas coords
        self.node_state = {i: "unvisited" for i in range(1, n + 1)}

        # Canvas
        canvas_w = max(p[0] for p in pos.values()) + 80
        canvas_h = max(p[1] for p in pos.values()) + 80
        self.canvas = tk.Canvas(root, width=canvas_w, height=canvas_h, bg="white")
        self.canvas.pack(padx=10, pady=10)

        # Log box
        self.log_box = tk.Text(root, height=8, width=50, font=("Courier", 10))
        self.log_box.pack(padx=10, pady=(0, 10))

        self.draw_graph()
        self.log(f"Starting {'BFS' if algo == 'bfs' else 'DFS'} from node {start}...\n")

        # Run after window opens
        self.root.after(400, lambda: self.run(algo, start))

    def log(self, text):
        print(text)
        self.log_box.insert(tk.END, text + "\n")
        self.log_box.see(tk.END)
        self.root.update()

    def color_for(self, state):
        return {
            "unvisited": "white",
            "queued":    "#f0a500",
            "current":   "#27ae60",
            "visited":   "#2980b9",
        }.get(state, "white")

    def draw_graph(self):
        self.canvas.delete("all")

        # Draw edges
        for u in range(1, self.n + 1):
            for v in self.adj[u]:
                if v > u:
                    x1, y1 = self.pos[u]
                    x2, y2 = self.pos[v]
                    self.canvas.create_line(x1, y1, x2, y2, fill="#aaa", width=2)

        # Draw nodes
        self.node_items = {}
        for i in range(1, self.n + 1):
            x, y = self.pos[i]
            color = self.color_for(self.node_state[i])
            oval = self.canvas.create_oval(
                x - NODE_R, y - NODE_R, x + NODE_R, y + NODE_R,
                fill=color, outline="#555", width=2
            )
            label = self.canvas.create_text(x, y, text=str(i), font=("Arial", 13, "bold"))
            self.node_items[i] = (oval, label)

        self.root.update()

    def update_node(self, node, state):
        self.node_state[node] = state
        oval, _ = self.node_items[node]
        self.canvas.itemconfig(oval, fill=self.color_for(state))
        self.root.update()
        self.log(f"  Node {node} -> {state.upper()}")

    def run(self, algo, start):
        if algo == "bfs":
            order = bfs(self.adj, self.n, start, self.update_node)
        else:
            order = dfs(self.adj, self.n, start, self.update_node)

        self.log(f"\nTraversal complete!")
        self.log(f"Order: {' -> '.join(map(str, order))}")


# ---------------- LAYOUT (circle) ---------------- #

def circle_layout(n, cx=250, cy=220, r=160):
    import math
    pos = {}
    for i in range(1, n + 1):
        angle = (2 * math.pi * (i - 1) / n) - math.pi / 2
        pos[i] = (int(cx + r * math.cos(angle)), int(cy + r * math.sin(angle)))
    return pos


# ---------------- MAIN ---------------- #

def main():
    print("=" * 40)
    print("       Graph BFS / DFS Visualizer")
    print("=" * 40)

    n = int(input("\nEnter number of nodes: "))
    adj = [[] for _ in range(n + 1)]

    edges = int(input("Enter number of edges: "))
    print("Enter each edge as 'u v' (space separated):")
    for i in range(edges):
        u, v = map(int, input(f"  Edge {i+1}: ").split())
        adj[u].append(v)
        adj[v].append(u)

    print("\nChoose algorithm:")
    print("  1. BFS")
    print("  2. DFS")
    ch = int(input("Choice (1/2): "))
    algo = "bfs" if ch == 1 else "dfs"

    start = int(input(f"Enter start node (1 to {n}): "))

    pos = circle_layout(n)

    root = tk.Tk()
    app = App(root, adj, n, pos, algo, start)
    root.mainloop()


if __name__ == "__main__":
    main()