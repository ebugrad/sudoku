import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import time
import random


class SudokuSolver:
    def __init__(self):
        self.board = [[0 for _ in range(9)] for _ in range(9)]

    def is_valid(self, num, pos):
        row, col = pos
        if num in self.board[row]:
            return False
        if any(num == self.board[i][col] for i in range(9)):
            return False
        start_row, start_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(start_row, start_row + 3):
            for j in range(start_col, start_col + 3):
                if self.board[i][j] == num:
                    return False
        return True

    def solve(self):
        empty = self.find_empty()
        if not empty:
            return True
        row, col = empty
        for i in range(1, 10):
            if self.is_valid(i, (row, col)):
                self.board[row][col] = i
                if self.solve():
                    return True
                self.board[row][col] = 0
        return False

    def find_empty(self):
        for i in range(9):
            for j in range(9):
                if self.board[i][j] == 0:
                    return i, j
        return None


class SudokuGenerator:
    def __init__(self):
        self.board = [[0] * 9 for _ in range(9)]
        self.solver = SudokuSolver()

    def generate(self, difficulty="Medium"):
        self.board = [[0] * 9 for _ in range(9)]
        for i in range(0, 9, 3):
            self.fill_box(i, i)
        self.solver.board = [row[:] for row in self.board]
        self.solver.solve()
        self.board = self.solver.board
        attempts = {"Easy": 30, "Medium": 45, "Hard": 58}.get(difficulty, 45)
        self.remove_digits(attempts)
        return self.board

    def fill_box(self, row_start, col_start):
        for i in range(3):
            for j in range(3):
                while True:
                    num = random.randint(1, 9)
                    if self.is_safe_in_box(row_start, col_start, num):
                        self.board[row_start + i][col_start + j] = num
                        break

    def is_safe_in_box(self, row_start, col_start, num):
        for i in range(3):
            for j in range(3):
                if self.board[row_start + i][col_start + j] == num:
                    return False
        return True

    def remove_digits(self, count):
        while count > 0:
            row = random.randint(0, 8)
            col = random.randint(0, 8)
            if self.board[row][col] != 0:
                self.board[row][col] = 0
                count -= 1


class GUI:
    def __init__(self, window):
        self.window = window
        self.window.title("Sudoku Master")
        self.bg_color = "#2c3e50"
        self.window.configure(bg=self.bg_color)

        self.generator = SudokuGenerator()
        self.game_won = False  # Flag to prevent multiple victory messages

        # Matrix to track which cells are locked
        self.locked_cells = [[False] * 9 for _ in range(9)]

        # --- WIDGET SETUP ---
        self.entries = []
        font = ('Arial', 20, 'bold')
        self.grid_colors = ['#ffffff', '#ecf0f1']

        title_label = tk.Label(window, text="SUDOKU MASTER", bg=self.bg_color, fg="#ecf0f1",
                               font=("Arial", 24, "bold"))
        title_label.pack(pady=(20, 10))

        grid_frame = tk.Frame(window, bg="#34495e", bd=5)
        grid_frame.pack(pady=10)

        for i in range(9):
            self.entries.append([])
            for j in range(9):
                color = self.grid_colors[(i // 3 + j // 3) % 2]
                e = tk.Entry(grid_frame, width=3, font=font, justify="center", bg=color,
                             fg="#2c3e50", relief="sunken", bd=2)

                pad_top, pad_left = 1, 1
                if i % 3 == 0 and i != 0: pad_top = 8
                if j % 3 == 0 and j != 0: pad_left = 8

                e.grid(row=i, column=j, padx=(pad_left, 1), pady=(pad_top, 1))

                # We handle lock control by capturing the KeyPress event
                e.bind('<KeyPress>', lambda event, r=i, c=j: self.on_key_press(event, r, c))
                e.bind('<KeyRelease>', lambda event, r=i, c=j: self.on_key_release(event, r, c))
                e.bind('<Up>', lambda event, r=i, c=j: self.navigate(r - 1, c))
                e.bind('<Down>', lambda event, r=i, c=j: self.navigate(r + 1, c))
                e.bind('<Left>', lambda event, r=i, c=j: self.navigate(r, c - 1))
                e.bind('<Right>', lambda event, r=i, c=j: self.navigate(r, c + 1))

                self.entries[i].append(e)

        control_frame = tk.Frame(window, bg=self.bg_color)
        control_frame.pack(pady=15, fill="x", padx=40)

        lbl_diff = tk.Label(control_frame, text="Difficulty:", bg=self.bg_color, fg="white", font=("Arial", 12, "bold"))
        lbl_diff.pack(side="left")

        self.difficulty_var = tk.StringVar(value="Medium")
        difficulty_menu = ttk.Combobox(control_frame, textvariable=self.difficulty_var,
                                       values=["Easy", "Medium", "Hard"], state="readonly", width=10,
                                       font=("Arial", 11))
        difficulty_menu.pack(side="left", padx=10)

        btn_new = tk.Button(control_frame, text="NEW GAME", command=self.generate_new_game,
                            bg="#a29bfe", fg="#2c3e50", font=("Arial", 10, "bold"),
                            relief="raised", bd=3, padx=10)
        btn_new.pack(side="right")

        btn_frame = tk.Frame(window, bg=self.bg_color)
        btn_frame.pack(pady=10)

        button_fg_color = "#2c3e50"

        self.action_buttons = [
            ("SOLVE", self.solve_sudoku, "#55efc4"),
            ("CHECK", self.check_board, "#74b9ff"),
            ("HINT", self.smart_hint, "#ffeaa7"),
        ]

        self.file_buttons = [
            ("CLEAR", self.clear_board, "#ff7675"),
            ("SAVE", self.save_board, "#dfe6e9"),
            ("OPEN", self.open_board, "#b2bec3")
        ]

        for i, (text, cmd, bg_color) in enumerate(self.action_buttons):
            btn = tk.Button(btn_frame, text=text, command=cmd,
                            bg=bg_color, fg=button_fg_color,
                            activebackground="#dfe6e9", activeforeground=button_fg_color,
                            width=10, height=2, font=("Arial", 11, "bold"),
                            relief="raised", bd=2)
            btn.grid(row=0, column=i, padx=8, pady=8)

        for i, (text, cmd, bg_color) in enumerate(self.file_buttons):
            btn = tk.Button(btn_frame, text=text, command=cmd,
                            bg=bg_color, fg=button_fg_color,
                            activebackground="#dfe6e9", activeforeground=button_fg_color,
                            width=10, height=1, font=("Arial", 10, "bold"),
                            relief="raised", bd=2)
            btn.grid(row=1, column=i, padx=8, pady=8)

        self.message = tk.Label(window, text="Ready to play!",
                                font=("Arial", 12), bg=self.bg_color, fg="#f1c40f")
        self.message.pack(side="bottom", pady=20)

        # Dynamic Sizing & Focus
        self.window.update_idletasks()
        req_width = self.window.winfo_reqwidth()
        req_height = self.window.winfo_reqheight()
        screen_width = self.window.winfo_screenwidth()
        screen_height = self.window.winfo_screenheight()
        x_coordinate = int((screen_width / 2) - (req_width / 2))
        y_coordinate = int((screen_height / 2) - (req_height / 2))
        self.window.geometry(f"{req_width}x{req_height}+{x_coordinate}+{y_coordinate}")
        self.window.resizable(False, False)

        self.window.lift()
        self.window.attributes('-topmost', True)
        self.window.after_idle(self.window.attributes, '-topmost', False)
        self.window.focus_force()

    # --- KEY LOGIC ---
    def on_key_press(self, event, row, col):
        # Prevent modification of locked cells
        if self.locked_cells[row][col]:
            if event.keysym in ('Up', 'Down', 'Left', 'Right'):
                return None
            return "break"
        return None

    def generate_new_game(self):
        self.game_won = False
        difficulty = self.difficulty_var.get()
        self.message.config(text=f"Generating {difficulty} puzzle...", fg="#f39c12")
        self.window.update()

        self.reset_entire_board()

        new_board = self.generator.generate(difficulty)
        for i in range(9):
            for j in range(9):
                if new_board[i][j] != 0:
                    self.entries[i][j].insert(0, str(new_board[i][j]))
                    self.entries[i][j].config(fg="#2c3e50")
                    self.locked_cells[i][j] = True
                else:
                    self.entries[i][j].config(fg="#2980b9")  # User input color
                    self.locked_cells[i][j] = False

        self.message.config(text=f"New {difficulty} game started!", fg="#55efc4")

    def reset_entire_board(self):
        for i in range(9):
            for j in range(9):
                self.entries[i][j].delete(0, tk.END)
                color = self.grid_colors[(i // 3 + j // 3) % 2]
                self.entries[i][j].config(bg=color)
                self.locked_cells[i][j] = False

    def clear_board(self):
        if messagebox.askyesno("Clear", "Clear your moves? (Original puzzle remains)"):
            for i in range(9):
                for j in range(9):
                    if not self.locked_cells[i][j]:
                        self.entries[i][j].delete(0, tk.END)
            self.message.config(text="Board cleared (Originals kept).", fg="#bdc3c7")

    def get_board(self):
        return [[int(e.get()) if e.get().isdigit() else 0 for e in row] for row in self.entries]

    def navigate(self, row, col):
        row = row % 9
        col = col % 9
        self.entries[row][col].focus_set()

    def on_key_release(self, event, row, col):
        if not self.locked_cells[row][col]:
            self.entries[row][col].config(fg="#2980b9")

        entry = self.entries[row][col]
        val = entry.get()

        # Navigation logic
        if event.keysym in ('Up', 'Down', 'Left', 'Right'): return

        # Input validation logic
        if not val: return
        if len(val) > 1:
            new_val = val[-1]
            if new_val.isdigit() and 1 <= int(new_val) <= 9:
                entry.delete(0, tk.END)
                entry.insert(0, new_val)
            else:
                entry.delete(0, tk.END)
                if val[0].isdigit() and 1 <= int(val[0]) <= 9:
                    entry.insert(0, val[0])
            # Don't return here, check completion
        elif not (val.isdigit() and 1 <= int(val) <= 9):
            entry.delete(0, tk.END)

        # --- CHECK IF SOLVED AFTER EVERY INPUT ---
        if not self.game_won:
            self.check_completion()

    def check_completion(self):
        """Checks if the board is filled and valid."""
        board = self.get_board()

        # 1. Check for empty cells
        for i in range(9):
            for j in range(9):
                if board[i][j] == 0:
                    return  # Not full yet

        # 2. Check validity
        solver = SudokuSolver()
        solver.board = board

        # We need to temporarily remove each number to validate it against others
        for i in range(9):
            for j in range(9):
                val = board[i][j]
                solver.board[i][j] = 0
                if not solver.is_valid(val, (i, j)):
                    return  # Invalid placement found
                solver.board[i][j] = val

        # If we reach here, the game is won!
        self.game_won = True
        self.message.config(text="CONGRATULATIONS! PUZZLE SOLVED! 🎉", fg="#f1c40f")
        messagebox.showinfo("Victory!", "Congratulations! You have solved the puzzle correctly! 🎉")

    def solve_sudoku(self):
        self.message.config(text="Solving...", fg="#f39c12")
        self.window.update_idletasks()
        board = self.get_board()
        solver = SudokuSolver()
        solver.board = board
        start = time.time()
        if solver.solve():
            for i in range(9):
                for j in range(9):
                    self.entries[i][j].delete(0, tk.END)
                    self.entries[i][j].insert(0, str(solver.board[i][j]))
            duration = round(time.time() - start, 2)
            self.message.config(text=f"Solved! Time: {duration}s", fg="#55efc4")
        else:
            self.message.config(text="No solution found.", fg="#ff7675")

    def check_board(self):
        board = self.get_board()
        solver = SudokuSolver()
        solver.board = board
        is_empty = True
        for i in range(9):
            for j in range(9):
                val = board[i][j]
                if val != 0:
                    is_empty = False
                    if self.locked_cells[i][j]: continue

                    solver.board[i][j] = 0
                    if not solver.is_valid(val, (i, j)):
                        self.message.config(text=f"Error: Row {i + 1}, Col {j + 1}", fg="#ff7675")
                        self.entries[i][j].config(bg="#ff7675", fg="white")
                        self.window.after(2000, lambda r=i, c=j: self.restore_color(r, c))
                        return
                    solver.board[i][j] = val
        if is_empty:
            self.message.config(text="Board is empty.", fg="#bdc3c7")
        else:
            self.message.config(text="Board looks valid!", fg="#74b9ff")
            if not self.game_won: self.check_completion()  # Also check for win on manual check

    def restore_color(self, row, col):
        color = self.grid_colors[(row // 3 + col // 3) % 2]
        fg_color = "#2c3e50" if self.locked_cells[row][col] else "#2980b9"
        self.entries[row][col].config(bg=color, fg=fg_color)

    def smart_hint(self):
        board = self.get_board()
        empties = [(i, j) for i in range(9) for j in range(9) if board[i][j] == 0]
        if not empties:
            self.message.config(text="Board is full!", fg="#55efc4")
            if not self.game_won: self.check_completion()
            return
        solver = SudokuSolver()
        solver.board = [row[:] for row in board]
        if not solver.solve():
            self.message.config(text="Cannot solve state.", fg="#ff7675")
            return
        r, c = random.choice(empties)
        self.entries[r][c].insert(0, str(solver.board[r][c]))
        self.entries[r][c].config(bg="#ffeaa7", fg="black")
        self.message.config(text=f"Hint: ({r + 1},{c + 1})", fg="#ffeaa7")
        self.window.after(1000, lambda: self.restore_color(r, c))

        # Check completion after a hint
        if not self.game_won:
            self.check_completion()

    def save_board(self):
        board = self.get_board()
        path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text Files", "*.txt")])
        if path:
            try:
                with open(path, "w") as f:
                    for row in board: f.write(" ".join(map(str, row)) + "\n")
                self.message.config(text="Saved.", fg="#55efc4")
            except Exception as e:
                self.message.config(text=f"Error: {e}", fg="#ff7675")

    def open_board(self):
        path = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
        if path:
            try:
                with open(path, "r") as f:
                    lines = f.readlines()
                self.reset_entire_board()
                for i, line in enumerate(lines):
                    if i >= 9: break
                    values = list(map(int, line.strip().split()))
                    for j in range(min(len(values), 9)):
                        if values[j] != 0:
                            self.entries[i][j].insert(0, str(values[j]))
                            self.entries[i][j].config(fg="#2980b9")
                self.message.config(text="Loaded.", fg="#74b9ff")
            except Exception as e:
                self.message.config(text=f"Error: {e}", fg="#ff7675")


if __name__ == "__main__":
    root = tk.Tk()
    GUI(root)
    root.mainloop()