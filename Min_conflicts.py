import tkinter as tk
import random

class NQueensMinConflicts:
    def __init__(self, n=8):
        self.n = n

    def get_conflicts(self, board, row, col):
        conflicts = 0
        for c in range(self.n):
            if c == col or board[c] == -1: continue
            r = board[c]
            if r == row or abs(r - row) == abs(c - col):
                conflicts += 1
        return conflicts

    def get_total_conflicts(self, board):
        conflicted_cols = []
        for col in range(self.n):
            if self.get_conflicts(board, board[col], col) > 0:
                conflicted_cols.append(col)
        return conflicted_cols

    def generator(self, max_steps=1000):

        board = [random.randint(0, self.n - 1) for _ in range(self.n)]
        yield list(board), False

        for _ in range(max_steps):
            conflicted_cols = self.get_total_conflicts(board)
            if not conflicted_cols:
                yield list(board), True  
                return

            col = random.choice(conflicted_cols)
            min_conflict = float('inf')
            best_rows = []
            for row in range(self.n):
                conflicts = self.get_conflicts(board, row, col)
                if conflicts < min_conflict:
                    min_conflict = conflicts
                    best_rows = [row]
                elif conflicts == min_conflict:
                    best_rows.append(row)
            
            board[col] = random.choice(best_rows)
            yield list(board), False

        yield list(board), True 


class MinConflictsApp:
    def __init__(self, root, n=8):
        self.root = root
        self.n = n
        self.root.title(f"{n}-Queens: Min-Conflicts")
        self.root.geometry("600x700")
        self.root.configure(bg="#f0f2f5")

        self.CELL_SIZE = 60
        self.is_running = False
        self.step_count = 0

        self.create_widgets()
        self.draw_board([-1] * self.n)

    def create_widgets(self):
        tk.Label(
            self.root, text=f"THUẬT TOÁN MIN-CONFLICTS ({self.n} QUÂN HẬU)",
            font=("Helvetica", 16, "bold"), bg="#f0f2f5"
        ).pack(pady=10)

        self.canvas = tk.Canvas(
            self.root, width=self.n * self.CELL_SIZE, height=self.n * self.CELL_SIZE,
            bg="white", highlightthickness=2, highlightbackground="#333"
        )
        self.canvas.pack(pady=10)

        self.btn_run = tk.Button(
            self.root, text=" CHẠY  ", font=("Arial", 12, "bold"),
            bg="#ea580c", fg="white", command=self.start_solver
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
        self.status_lbl.config(text="Đang sửa xung đột...", fg="#ea580c")
        
        self.gen = NQueensMinConflicts(self.n).generator()
        self.process_step()

    def process_step(self):
        try:
            board, is_done = next(self.gen)
            self.step_count += 1
            self.draw_board(board)

            if is_done:
                csp = NQueensMinConflicts(self.n)
                if not csp.get_total_conflicts(board):
                    self.status_lbl.config(text=f"Thành công! Số bước: {self.step_count}", fg="#16a34a")
                else:
                    self.status_lbl.config(text="Thất bại", fg="#dc2626")
                self.is_running = False
                self.btn_run.config(state=tk.NORMAL)
                return

            self.root.after(50, self.process_step)
            
        except StopIteration:
            self.is_running = False
            self.btn_run.config(state=tk.NORMAL)


if __name__ == "__main__":
    window = tk.Tk()
    app = MinConflictsApp(window, n=8)
    window.mainloop()