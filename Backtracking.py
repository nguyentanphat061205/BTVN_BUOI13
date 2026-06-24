import tkinter as tk

class NQueensBacktracking:
    def __init__(self, n=8):
        self.n = n

    def is_safe(self, board, row, col):
        for c in range(col):
            r = board[c]
            if r == row or abs(r - row) == abs(c - col):
                return False
        return True

    def generator(self):
        board = [-1] * self.n

        def solve(col):
            if col >= self.n:
                return True
            for row in range(self.n):
                if self.is_safe(board, row, col):
                    board[col] = row
                    yield list(board), False 
                    
                    if (yield from solve(col + 1)):
                        return True
                        
                    board[col] = -1  
                    yield list(board), False
            return False

        yield from solve(0)
        yield list(board), True  


class BacktrackingApp:
    def __init__(self, root, n=8):
        self.root = root
        self.n = n
        self.root.title(f"{n}-Queens: Backtracking")
        self.root.geometry("600x700")
        self.root.configure(bg="#f0f2f5")

        self.CELL_SIZE = 60
        self.is_running = False
        self.step_count = 0

        self.create_widgets()
        self.draw_board([-1] * self.n)

    def create_widgets(self):
        tk.Label(
            self.root, text=f"THUẬT TOÁN BACKTRACKING ({self.n} QUÂN HẬU)",
            font=("Helvetica", 16, "bold"), bg="#f0f2f5"
        ).pack(pady=10)

        self.canvas = tk.Canvas(
            self.root, width=self.n * self.CELL_SIZE, height=self.n * self.CELL_SIZE,
            bg="white", highlightthickness=2, highlightbackground="#333"
        )
        self.canvas.pack(pady=10)

        self.btn_run = tk.Button(
            self.root, text=" CHẠY TÌM KIẾM ", font=("Arial", 12, "bold"),
            bg="#0284c7", fg="white", command=self.start_solver
        )
        self.btn_run.pack(pady=10)

        self.status_lbl = tk.Label(
            self.root, text="Sẵn sàng", font=("Consolas", 12), bg="#f0f2f5"
        )
        self.status_lbl.pack(pady=5)

    def draw_board(self, board):
        self.canvas.delete("all")
        for r in range(self.n):
            for c in range(self.n):
                color = "#fef08a" if (r + c) % 2 == 0 else "#ca8a04"
                x1, y1 = c * self.CELL_SIZE, r * self.CELL_SIZE
                x2, y2 = x1 + self.CELL_SIZE, y1 + self.CELL_SIZE
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="")

                if board[c] == r:
                    self.canvas.create_text((x1+x2)/2, (y1+y2)/2, text="♛", font=("Arial", 32), fill="#1e293b")

    def start_solver(self):
        if self.is_running: return
        self.is_running = True
        self.step_count = 0
        self.btn_run.config(state=tk.DISABLED)
        self.status_lbl.config(text="Đang giải...", fg="#0284c7")
        
        self.gen = NQueensBacktracking(self.n).generator()
        self.process_step()

    def process_step(self):
        try:
            board, is_done = next(self.gen)
            self.step_count += 1
            self.draw_board(board)

            if is_done:
                if -1 not in board:
                    self.status_lbl.config(text=f"Thành công! Số bước: {self.step_count}", fg="#16a34a")
                else:
                    self.status_lbl.config(text="Thất bại", fg="#dc2626")
                self.is_running = False
                self.btn_run.config(state=tk.NORMAL)
                return

            self.root.after(120, self.process_step) 
            
        except StopIteration:
            self.is_running = False
            self.btn_run.config(state=tk.NORMAL)


if __name__ == "__main__":
    window = tk.Tk()
    app = BacktrackingApp(window, n=8)
    window.mainloop()