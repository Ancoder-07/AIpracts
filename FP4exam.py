import tkinter as tk
import time

CELL_SIZE = 50

class NQueensUI:
    def __init__(self, root, n):
        self.root = root
        self.n = n
        self.root.title(f"{n}-Queens Visualizer")

        self.board = [['.' for _ in range(n)] for _ in range(n)]

        # constraints
        self.cols = [False]*n
        self.main_diag = [False]*(2*n-1)
        self.anti_diag = [False]*(2*n-1)

        # UI
        self.canvas = tk.Canvas(root,
                                width=n*CELL_SIZE,
                                height=n*CELL_SIZE)
        self.canvas.pack()

        self.log_box = tk.Text(root, height=10, width=60)
        self.log_box.pack()

        btn = tk.Button(root, text="Start", command=self.start)
        btn.pack(pady=10)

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

                color = "white" if (i+j)%2==0 else "lightgray"

                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color)

                if self.board[i][j] == 'Q':
                    self.canvas.create_text(
                        (x1+x2)//2,
                        (y1+y2)//2,
                        text="♛",
                        font=("Arial", 24),
                        fill="red"
                    )

        self.root.update()

    # ---------- BACKTRACKING ---------- #
    def start(self):
        self.row = 0
        self.solve_step()

    def solve_step(self):
        if self.row == self.n:
            self.log("✅ Solution Found!")
            return

        self.col = 0
        self.try_col()

    def try_col(self):
        if self.col >= self.n:
            # backtrack
            self.row -= 1
            if self.row < 0:
                self.log("❌ No Solution")
                return

            # find and remove queen from previous row
            for c in range(self.n):
                if self.board[self.row][c] == 'Q':
                    self.log(f"Backtracking from ({self.row},{c})")

                    self.board[self.row][c] = '.'
                    self.cols[c] = False
                    self.main_diag[self.row-c+self.n-1] = False
                    self.anti_diag[self.row+c] = False

                    self.draw_board()
                    self.col = c + 1
                    self.root.after(500, self.try_col)
                    return

        r, c = self.row, self.col
        md = r - c + self.n - 1
        ad = r + c

        self.log(f"Trying ({r},{c})")

        if not self.cols[c] and not self.main_diag[md] and not self.anti_diag[ad]:
            # place queen
            self.board[r][c] = 'Q'
            self.cols[c] = True
            self.main_diag[md] = True
            self.anti_diag[ad] = True

            self.log(f"Placed at ({r},{c})")

            self.draw_board()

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