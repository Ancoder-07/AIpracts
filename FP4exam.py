import tkinter as tk

CELL_SIZE = 50

class NQueensUI:
    def __init__(self, root, n):
        self.root = root
        self.n = n
        self.root.title(f"{n}-Queens Visualizer (Backtracking + Branch & Bound)")

        self.board = [['.' for _ in range(n)] for _ in range(n)]

        # constraints
        self.cols = [False] * n
        self.main_diag = [False] * (2 * n - 1)
        self.anti_diag = [False] * (2 * n - 1)

        # UI
        self.canvas = tk.Canvas(root,
                                width=n * CELL_SIZE,
                                height=n * CELL_SIZE)
        self.canvas.pack()

        self.log_box = tk.Text(root, height=12, width=60)
        self.log_box.pack()

        # Method selector
        frame = tk.Frame(root)
        frame.pack(pady=5)

        self.method_var = tk.StringVar(value="backtracking")

        tk.Radiobutton(frame, text="Backtracking", variable=self.method_var,
                       value="backtracking").pack(side=tk.LEFT, padx=10)
        tk.Radiobutton(frame, text="Branch & Bound", variable=self.method_var,
                       value="branch_bound").pack(side=tk.LEFT, padx=10)

        btn = tk.Button(root, text="Start", command=self.start)
        btn.pack(pady=5)

        self.draw_board()

    def log(self, text):
        print(text)
        self.log_box.insert(tk.END, text + "\n")
        self.log_box.see(tk.END)

    def draw_board(self):
        self.canvas.delete("all")

        for i in range(self.n):
            for j in range(self.n):
                x1 = j * CELL_SIZE
                y1 = i * CELL_SIZE
                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE

                color = "white" if (i + j) % 2 == 0 else "lightgray"

                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color)

                if self.board[i][j] == 'Q':
                    self.canvas.create_text(
                        (x1 + x2) // 2,
                        (y1 + y2) // 2,
                        text="♛",
                        font=("Arial", 24),
                        fill="red"
                    )

        self.root.update()

    # -------- BRANCH AND BOUND: bounding function -------- #
    # Returns False (prune!) if any unplaced row has ZERO safe columns available
    def bound(self, current_row):
        for row in range(current_row, self.n):
            safe_found = False
            for col in range(self.n):
                md = row - col + self.n - 1
                ad = row + col
                if not self.cols[col] and not self.main_diag[md] and not self.anti_diag[ad]:
                    safe_found = True
                    break
            if not safe_found:
                return False  # Prune: this branch can never lead to a solution
        return True  # All remaining rows have at least one safe column

    # -------- RESET -------- #
    def reset_state(self):
        self.board = [['.' for _ in range(self.n)] for _ in range(self.n)]
        self.cols = [False] * self.n
        self.main_diag = [False] * (2 * self.n - 1)
        self.anti_diag = [False] * (2 * self.n - 1)
        self.log_box.delete("1.0", tk.END)
        self.draw_board()

    # -------- START -------- #
    def start(self):
        self.reset_state()
        self.row = 0

        method = self.method_var.get()
        if method == "backtracking":
            self.log("=== Method: Backtracking ===\n")
            self.log("Backtracking explores all possibilities and")
            self.log("undoes placements when a conflict is found.\n")
        else:
            self.log("=== Method: Branch & Bound ===\n")
            self.log("Branch & Bound adds a bounding function on top of")
            self.log("backtracking. Before going deeper, it checks if every")
            self.log("remaining row still has at least one safe column.")
            self.log("If any row has ZERO safe columns → prune the branch!\n")

        self.solve_step()

    # -------- SOLVER (shared entry point) -------- #
    def solve_step(self):
        if self.row == self.n:
            self.log("✅ Solution Found!")
            return

        self.col = 0
        self.try_col()

    def try_col(self):
        if self.col >= self.n:
            # Backtrack
            self.row -= 1
            if self.row < 0:
                self.log("❌ No Solution")
                return

            for c in range(self.n):
                if self.board[self.row][c] == 'Q':
                    self.log(f"Backtracking from ({self.row},{c})")

                    self.board[self.row][c] = '.'
                    self.cols[c] = False
                    self.main_diag[self.row - c + self.n - 1] = False
                    self.anti_diag[self.row + c] = False

                    self.draw_board()
                    self.col = c + 1
                    self.root.after(500, self.try_col)
                    return

        r, c = self.row, self.col
        md = r - c + self.n - 1
        ad = r + c

        self.log(f"Trying ({r},{c})")

        if not self.cols[c] and not self.main_diag[md] and not self.anti_diag[ad]:
            # Place queen
            self.board[r][c] = 'Q'
            self.cols[c] = True
            self.main_diag[md] = True
            self.anti_diag[ad] = True

            self.log(f"Placed at ({r},{c})")
            self.draw_board()

            # ---- BRANCH & BOUND CHECK ---- #
            if self.method_var.get() == "branch_bound":
                if not self.bound(r + 1):
                    # Bounding function says NO solution possible from here → prune
                    self.log(f"  [BOUND] Pruning branch at ({r},{c}) — a future row has no safe column!")

                    # Remove queen and try next column
                    self.board[r][c] = '.'
                    self.cols[c] = False
                    self.main_diag[md] = False
                    self.anti_diag[ad] = False

                    self.draw_board()
                    self.col += 1
                    self.root.after(400, self.try_col)
                    return
                else:
                    self.log(f"  [BOUND] Branch looks promising — continuing...")

            self.row += 1
            self.root.after(500, self.solve_step)
            return

        self.col += 1
        self.root.after(200, self.try_col)


# ---------- MAIN ---------- #
if __name__ == "__main__":
    n = int(input("Enter N: "))

    root = tk.Tk()
    app = NQueensUI(root, n)
    root.mainloop()