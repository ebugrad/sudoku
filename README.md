# 🧩 Sudoku Master

**Sudoku Master** is a fully functional desktop Sudoku game built with **Python** and **Tkinter**. It features a generated puzzle system with varying difficulties, a recursive backtracking solver, and a user-friendly GUI to play, save, and load games.

## 🌟 Features

* **Dynamic Puzzle Generation:** Generates unique Sudoku puzzles with three difficulty levels: *Easy, Medium, Hard*.
* **Backtracking Solver:** Includes a powerful algorithm capable of solving any valid board instantly.
* **Smart Hint System:** Stuck? The game calculates the correct value for a random empty cell using the solver logic.
* **Real-time Validation:** Checks input validity (row, column, and 3x3 box constraints) dynamically.
* **Save & Load:** Save your progress to a `.txt` file and resume later.
* **GUI Controls:** Keyboard navigation (Arrow keys) and intuitive button controls.


## 🚀 Installation & Usage

### Prerequisites
* Python 3.x
* Tkinter (Included with standard Python installations)

### Running the Game

1.  **Clone the repository:**
    ```bash
    git clone (https://github.com/ebugrad/sudoku.git)
    cd sudoku
    ```

2.  **Run the application:**
    ```bash
    python sudoku.py
    ```

## 🎮 Controls & Instructions

* **Navigation:** Click a cell or use **Arrow Keys** to move.
* **Input:** Type numbers **1–9** to fill a cell. Use **Delete** or **0** to clear a cell.
* **Buttons:**
    * `NEW GAME`: Generates a fresh board based on selected difficulty.
    * `SOLVE`: Automatically solves the entire puzzle using the algorithm.
    * `CHECK`: Validates the current board and highlights errors in red.
    * `HINT`: Fills a random empty cell with the correct number.
    * `SAVE/OPEN`: Manages game states via file I/O.

## 🛠️ Technical Details

This project demonstrates several core Computer Science concepts:

* **Recursion & Backtracking:** Used in the `SudokuSolver` class to find solutions and generate valid puzzles.
* **Object-Oriented Programming (OOP):** The code is structured into `SudokuSolver`, `SudokuGenerator`, and `GUI` classes.
* **Event Handling:** Tkinter bindings for keyboard inputs and real-time UI updates.

## 📄 License

This project is open-source and available under the MIT License.