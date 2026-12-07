# Unfilled cell: ⬛ [2]
# Filled cell: ⬜ [1]
# Crossed out cell: ❌ [0]
# Hints: 💡
# Lives: ❤️

from game.generate import *
import re

class Board:
    def __init__(self, difficulty):
        self.difficulty = difficulty
        self.board = generate_values(difficulty)
        self.col_hints = generate_vertical_hints(self.board)
        self.row_hints = generate_horizontal_hints(self.board)
        self.hints_left = difficulty.hints
        self.lives_left = difficulty.lives
        self.size = difficulty.size
        self.new_board = self.create_empty_board()
        self.progress = 0


    def create_empty_board(self):
        """Create an empty version of the board to start with"""
        new_board = []

        for _ in range(self.size):
            new_row = ([2]*self.size)
            new_board.append(new_row)

        return new_board


    def run_board(self):
        """Print board and process actions"""

        while True:
            self.print_board(1)
            # Take actions and run
            choice = self.run_menu()
            match choice[0]:
                # Check: 0=wrong, 1=correct, 2=game over, 3=error
                case 'f':
                    for cord in choice[1:]:
                        check = self.check_fill(cord)
                        if check == 2:
                            result = self.end_board(3)
                            return result
                case 'c':
                    for cord in choice[1:]:
                        check = self.check_cross(cord)
                        if check == 2:
                            result = self.end_board(3)
                            return result
                case 'h':
                    for cord in choice[1:]:
                        self.get_hint(cord)
                case 'gu':
                    result = self.end_board(2)
                    return result

            self.progress = self.check_progress()
            if self.progress >= 100:
                self.progress_bar()
                result = self.end_board(1)
                return result


    def run_menu(self):
        """Take and validate the input after displaying the board"""
        valid_pattern = re.compile(r"^(f|c|h)\s+(\d+\s*,\s*\d+)(?:\s+(\d+\s*,\s*\d+))?$", re.IGNORECASE)

        print("\nTo fill in cell, enter 'F #,#'  |  To cross out cell, enter 'C #,#'  |  To use hint, enter 'H #,#'")
        print("To select a line of cells (skipping filled/crossed ones), enter 'F/C/H #,# #,#' like 'F 1,1 5,1'")
        print("The # are the coordinates of the cell (row, column)    |    To give up, enter 'GU'")

        while True:
            action = input("Choice: ").strip().lower()

            if action == "gu":
                return ['gu', 0]

            match = valid_pattern.match(action)
            if not match:
                print("Invalid format. Please try again: ")
                continue

            act = match.group(1)
            coordinates = re.findall(r"(\d+)\s*,\s*(\d+)", action)
            cords = [[int(r)-1, int(c)-1] for r, c in coordinates]

            for row, col in cords:
                if not (0 <= row < self.size and 0 <= col < self.size):
                    print("Invalid coordinates. Please try again: ")
                    break
            else:
                if len(cords) == 1:
                    r, c = cords[0]
                    if self.new_board[r][c] != 2:
                        print("Invalid choice, cell already filled.")
                        continue
                    return [act, [r, c]]

                elif len(cords) == 2:
                    (r1, c1), (r2, c2) = cords

                    if r1 == r2:  # horizontal
                        cords = [[r1, c] for c in range(min(c1, c2), max(c1, c2)+1)]

                    elif c1 == c2:  # vertical
                        cords = [[r, c1] for r in range(min(r1, r2), max(r1, r2)+1)]

                    else:
                        print("Points must form a straight line.")
                        continue

                    valid_cells = []
                    for r, c in cords:
                        if self.new_board[r][c] == 2:
                            valid_cells.append([r, c])
                    if not valid_cells:
                        print("No valid cells in selection.")
                        continue

                    return [act] + valid_cells


    def check_fill(self, coords):
        """Check if given positions are correct"""
        cell = (self.board[coords[0]][coords[1]])
        if cell == 1:
            # Correct
            self.new_board[coords[0]][coords[1]] = 1
            return 1
        elif cell == 0:
            # Wrong
            if self.lives_left > 2:
                self.lives_left -= 1
                print(f"Incorrect action. Cell {coords[0]}, {coords[1]} should be crossed. \n{self.lives_left} lives left.")
                self.new_board[coords[0]][coords[1]] = 0
                return 0
            elif self.lives_left == 2:
                self.lives_left -= 1
                print(f"Incorrect action. Cell {coords[0]}, {coords[1]} should be crossed. \n1 life left.")
                self.new_board[coords[0]][coords[1]] = 0
                return 0
            else:
                return 2


    def check_cross(self, coords):
        """Check if given positions are correct"""
        cell = (self.board[coords[0]][coords[1]])
        if cell == 0:
            # Correct
            self.new_board[coords[0]][coords[1]] = 0
            return 1
        elif cell == 1:
            # Wrong
            if self.lives_left > 2:
                self.lives_left -= 1
                print(f"Incorrect action. Cell {coords[0]}, {coords[1]} should be filled. \n{self.lives_left} lives left.")
                self.new_board[coords[0]][coords[1]] = 1
                return 0
            elif self.lives_left == 2:
                self.lives_left -= 1
                print(f"Incorrect action. Cell {coords[0]}, {coords[1]} should be filled. \n1 life left.")
                self.new_board[coords[0]][coords[1]] = 1
                return 0
            else:
                return 2


    def get_hint(self, coords):
        """Check if given positions are correct"""
        if self.hints_left == 0:
            print("No hints left.")
        else:
            cell = (self.board[coords[0]][coords[1]])
            self.new_board[coords[0]][coords[1]] = cell
            self.hints_left -= 1


    def print_board(self, type):
        """Print the board"""

        if type == 0:
            board = self.board
        else:
            board = self.new_board

        self.progress_bar()

        width = 3
        cell_width = 2

        max_col_hint_height = max(len(h) for h in self.col_hints)
        max_row_hint_width = max(len(h) for h in self.row_hints)

        print_col_hints = []
        for hint in self.col_hints:
            padding = [""] * (max_col_hint_height - len(hint))
            print_col_hints.append(padding + hint)

        left_padding = max_row_hint_width * width + 2
        for line in range(max_col_hint_height):
            print(" "*left_padding, end="")
            for hints in print_col_hints:
                hint = hints[line]
                print(f"{str(hint):^{width}}", end="")
            print()

        print((" "*(left_padding)) + ("—"*self.size*width))

        for row in range(self.size):
            row_hint = self.row_hints[row]
            print_row_hint = (([""] * (max_row_hint_width - len(row_hint))) + row_hint)

            for hint in print_row_hint:
                print(f"{str(hint):>{width}}", end="")
            print(" |", end="")

            cell_num = 0
            for cell in board[row]:
                cell_num += 1
                if cell == 0:
                    section = "❌"
                elif cell == 1:
                    section = "⬜"
                elif cell == 2:
                    section = "⬛"
                print(f"{section:^{cell_width}}", end="")
                if (cell_num < self.size) and (cell_num % 5 == 0):
                    print("|", end="")
            print("|")

            row_num = row + 1
            if (row_num < self.size) and (row_num % 5 == 0):
                print((" "*(left_padding)) + ("—"*self.size*width))


        print((" "*(left_padding)) + ("—"*self.size*width))

        if self.hints_left == 0:
            hints = "None"
        else:
            hints = "💡"*self.hints_left

        if self.lives_left == 0:
            lives = "None"
        else:
            lives = "❤️ "*self.lives_left

        if self.size >= 10:
            print((" "*(left_padding-1)) + "Lives: " + lives + "    Hints: " + hints)
        else:
            print((" "*(left_padding-1)) + "Lives: " + lives)
            print((" "*(left_padding-1)) + "Hints: " + hints)



    def end_board(self, result):
        """Manage game results"""
        match result:
            case 1:
                # Win
                print("You win!")
                return 1
            case 2:
                #Give Up
                print("\nThank you for playing! The solution was:")
                self.print_board(0)
                return 2
            case 3:
                # Loss
                print("You have run out of lives.")
                print("Game Over")
                return 3

    def check_progress(self):
        """Return percentage of player filled cells"""
        tot = 0
        fill = 0

        for row in range(self.size):
            for col in range(self.size):
                if self.board[row][col] == 1:
                    tot += 1
                    if self.new_board[row][col] == 1:
                        fill += 1

        progress = int((fill/tot)*100)
        return progress


    def progress_bar(self):
        """Print progress bar"""
        fill = int((self.progress/100)*20)
        bar = "█" * fill + " " * (20-fill)
        print(f"\nCompleted: |{bar}|")
