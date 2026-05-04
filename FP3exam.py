import tkinter as tk
import time

CELL_WIDTH = 60
CELL_HEIGHT = 40

# ---------- LOGIC + UI ---------- #
class SortApp:
    def __init__(self, root, arr):
        self.root = root
        self.root.title("Selection Sort Visualizer")

        self.arr = arr
        self.n = len(arr)

        self.canvas = tk.Canvas(root,
                                width=self.n * CELL_WIDTH,
                                height=100)
        self.canvas.pack()

        # log box
        self.log_box = tk.Text(root, height=12, width=60)
        self.log_box.pack()

        btn = tk.Button(root, text="Start Sorting", command=self.start_sort)
        btn.pack(pady=10)

        self.draw_array(-1, -1, [])

    def log(self, text):
        print(text)
        self.log_box.insert(tk.END, text + "\n")
        self.log_box.see(tk.END)

    def draw_array(self, current, minimum, sorted_idx):
        self.canvas.delete("all")

        for i in range(self.n):
            x1 = i * CELL_WIDTH
            y1 = 20
            x2 = x1 + CELL_WIDTH
            y2 = y1 + CELL_HEIGHT

            color = "white"

            if i in sorted_idx:
                color = "lightgreen"
            elif i == current:
                color = "red"
            elif i == minimum:
                color = "blue"

            self.canvas.create_rectangle(x1, y1, x2, y2,
                                         fill=color, outline="black")

            self.canvas.create_text((x1+x2)//2, (y1+y2)//2,
                                    text=str(self.arr[i]), font=("Arial", 14))

        self.root.update()

    # -------- SORT WITH ANIMATION -------- #
    def start_sort(self):
        self.i = 0
        self.sorted_idx = []
        self.selection_step()

    def selection_step(self):
        if self.i >= self.n - 1:
            self.log("\nFinal Sorted Array: " + str(self.arr))
            self.draw_array(-1, -1, list(range(self.n)))
            return

        self.smallest = self.i
        self.j = self.i + 1

        self.log(f"\n{'---'*10}")
        self.log(f"Pass {self.i + 1}")
        self.log(f"{'---'*10}")

        self.compare_step()

    def compare_step(self):
        if self.j >= self.n:
            # swap phase
            if self.smallest != self.i:
                self.log(f"\nSwapping {self.arr[self.i]} and {self.arr[self.smallest]}")
                self.arr[self.i], self.arr[self.smallest] = self.arr[self.smallest], self.arr[self.i]
            else:
                self.log("\nNo swap needed")

            self.sorted_idx.append(self.i)
            self.i += 1

            self.root.after(700, self.selection_step)
            return

        self.log(f"\nComparing {self.arr[self.j]} with {self.arr[self.smallest]}")

        if self.arr[self.j] < self.arr[self.smallest]:
            self.smallest = self.j
            self.log(f" -> New smallest: {self.arr[self.smallest]}")

        self.draw_array(self.i, self.smallest, self.sorted_idx)

        self.j += 1
        self.root.after(600, self.compare_step)


# ---------- MAIN ---------- #
if __name__ == "__main__":
    n = int(input("Enter number of elements: "))
    arr = []

    for i in range(n):
        val = int(input(f"Enter value {i+1}: "))
        arr.append(val)

    root = tk.Tk()
    app = SortApp(root, arr)
    root.mainloop()