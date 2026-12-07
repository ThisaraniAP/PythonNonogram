import sys
from game.generate import *
from game.difficulty import get_difficulty, set_difficulty, get_default_difficulty
from game.gameboard import *
from game.analytics import *
from game.howtoplay import *

current_difficulty = get_default_difficulty()


def main():
    global current_difficulty
    menu()


def run_nonogram():
    print(f"\n\n~~~ Nonogram - {current_difficulty.level} ~~~")
    board = Board(current_difficulty)
    outcome = board.run_board()
    if current_difficulty.level != 'Custom':
        save_game(outcome, board)


def change_difficulty():
    print("\n~~~ Difficulty Selector ~~~")
    choices = ['1', '2', '3', '4']
    while True:
        print("1. Easy")
        print("2. Medium")
        print("3. Hard")
        print("4. Custom")
        print("Current difficulty: ", current_difficulty.level)
        choice = input("What difficulty would you like? (1-4): ")

        if choice not in choices:
            print("\nInvalid choice. \nPlease pick a number from 1 to 4 according to your selection:")
            continue
        else:
            if choice == '4':
                print("\nCustom game data is not saved for analytics.")
                confirm = input("Are you sure you want to switch to a custom difficulty? (Y/N): ").lower().strip()

                if confirm == 'n':
                    continue
                elif confirm == 'y':
                    break
                else:
                    print("Invalid confirmation.")
                    continue
            else:
                break

    if choice == '4':
        difficulty = set_difficulty()
    else:
        difficulty = get_difficulty(choice)

    return difficulty


def view_analytics():
    show_stats()


def menu():
    global current_difficulty
    print("\n~~~ Welcome to Nonogram! ~~~")

    while True:
        print("\n~~~ Nonogram Menu ~~~")
        print("1. Play Nonogram")
        print("2. Change Difficulty")
        print("3. View Analytics")
        print("4. Clear Data")
        print("5. How to Play")
        print("0. Exit")
        choice = input("What would you like to do? (0-5): ").strip()

        match choice:
            case '1':
                run_nonogram()
            case '2':
                current_difficulty = change_difficulty()
            case '3':
                view_analytics()
            case '4':
                clear_data()
            case '5':
                how_to_play()
            case '0':
                print("\nThank you for playing!")
                sys.exit(0)
            case _:
                print("Invalid choice. \nPlease pick a number from 0 to 5 according to your selection:")


if __name__ == "__main__":
    main()
