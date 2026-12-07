from dataclasses import dataclass

@dataclass
class Difficulty:
    level: str
    size: int
    density: float
    lives: int
    hints: int

difficulty_lvls = {
    '1': Difficulty(level='Easy', size=5, density=0.75, lives=5, hints=5),
    '2': Difficulty(level='Medium', size=10, density=0.60, lives=3, hints=3),
    '3': Difficulty(level='Hard', size=15, density=0.45, lives=1, hints=1),
}


def get_difficulty(level: str) -> Difficulty:
    """Return Difficulty"""
    if level not in difficulty_lvls:
        raise ValueError("Invalid difficulty.")
    return difficulty_lvls[level]


def get_default_difficulty():
    """Return Default Difficulty"""
    return difficulty_lvls['1']


def set_difficulty():
    """Create custom Difficulty"""

    print("\nCustom Difficulty Settings:")
    print("*Custom difficulty games do not count for analytics*")

    size = set_size()
    density = (set_density()/100)
    lives = set_lives()
    hints = set_hints()

    diff = Difficulty('Custom', size, density, lives, hints)
    return diff


def set_size():
    """Validate size input"""
    while True:
        size = input("Grid Size (4-25): ")
        try:
            size = int(size.strip())
        except ValueError:
            print("Invalid size. Please choose a number between 4 and 25.\n")
            continue

        if (size >= 4) and (size <= 25):
            return size
        else:
            print("Invalid size. Please choose a number between 3 and 25.\n")
            continue


def set_density():
    """Validate density input"""
    while True:
        density = input("Density of filled cells (20-90): ")
        try:
            density = int(density.strip())
        except ValueError:
            print("Invalid density. Please choose a number between 20 and 90.\n")
            continue

        if (density >= 20) and (density <= 90):
            return density
        else:
            print("Invalid density. Please choose a number between 20 and 90.\n")
            continue


def set_lives():
    """Validate lives input"""
    while True:
        lives = input("Number of lives: ")
        try:
            lives = int(lives.strip())
        except ValueError:
            print("Invalid size. Please choose a number.\n")
            continue

        if (lives >= 0) and (lives <= 500):
            return lives
        else:
            print("Invalid number of lives. Please choose a number between 0 and 500.\n")
            continue


def set_hints():
    """Validate hints input"""
    while True:
        hints = input("Number of hints: ")
        try:
            hints = int(hints.strip())
        except ValueError:
            print("Invalid size. Please choose a number.\n")
            continue

        if (hints >= 0) and (hints <= 500):
            return hints
        else:
            print("Invalid number of hints. Please choose a number between 0 and 500.\n")
            continue
