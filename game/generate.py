import random
from game.difficulty import get_difficulty

def generate_values(difficulty):
    """Generate the values for the board based on the difficulty"""

    size = difficulty.size
    full = difficulty.density
    empty = (1 - full)
    values = [0, 1]
    weight = [empty, full]

    board = []

    for _ in range(size):
        row = []
        for _ in range(size):
            cell = random.choices(values, weight)[0]
            row.append(cell)
        board.append(row)

    return board


def generate_horizontal_hints(board):
    """ Generate the hints list with a list containing the number of filled cells for each row """
    hints = []

    for row in board:
        hint = []
        count= 0

        for cell in row:
            if cell == 1:
                count += 1
                continue
            elif cell == 0:
                if count == 0:
                    continue
                else:
                    hint.append(count)
                    count = 0
                    continue

        if count != 0:
            hint.append(count)
        if len(hint) == 0:
            hint.append(0)

        hints.append(hint)
    return hints


def generate_vertical_hints(board):
    """Generate the hints list with a list containing the number of filled cells for each column"""
    hints = []
    size = len(board)

    for column in range(size):
        hint = []
        count = 0

        for row in board:
            cell = row[column]

            if cell == 1:
                count += 1
                continue
            elif cell == 0:
                if count == 0:
                    continue
                else:
                    hint.append(count)
                    count = 0
                    continue

        if count != 0:
            hint.append(count)
        if len(hint) == 0:
            hint.append(0)

        hints.append(hint)
    return hints
