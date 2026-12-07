def how_to_play():
    print("\n~~~ How to Play ~~~")
    while True:
        print("1. Quick Start")
        print("2. How to Play")
        print("3. Difficulty Selection")
        print("4. Game Analytics")
        print("0. Exit")
        choice = input("What would you like to read: ").lower().strip()
        match choice:
            case '1':
                print_quick_start()
            case '2':
                print_htp()
            case '3':
                print_diff()
            case '4':
                print_analytics()
            case '0':
                return
            case _:
                print("Invalid choice. \nPlease pick a number from 1 to 4 according to your selection:\n")


def get_continue():
    conti = input("Press enter to continue ->").strip()
    while True:
        if conti == "":
            print("\n")
            break
        else:
            conti = input("").strip()
            continue



def print_htp():
    print("""

~~~ Introduction ~~~

Nonograms are simple logic puzzles, starting with a blank grid.

Beside each row are the lengths of the runs of filled squares on that row.
Above each column are listed the lengths of the runs of filled squares in that column.
For example, ‘3 2’ means that row/column has 3 consecutive filled in squares, followed
by one or more consecutive empty squares, followed by 2 more consecutive filled squares.
There can be empty squares before and after this sequence as well.

The object of the puzzle is to figure out which of the squares in the grid should be
filled in, and which should be left empty/crossed out, based on the clues given for
each column and row. The resulting pattern of filled and empty squares then makes up
the puzzle.
""")
    get_continue()
    print("""
These games also have a progress bar at the top of the board, as well as hints and lives,
shown at the bottom of the game board as shown below.


~~~ Nonogram - Easy ~~~

Completed: |                    |
            1
         2  1  2  2  1
         1  1  2  1  1
        ———————————————
     2 |⬛ ⬛ ⬛ ⬛ ⬛ |
  1  2 |⬛ ⬛ ⬛ ⬛ ⬛ |
  2  2 |⬛ ⬛ ⬛ ⬛ ⬛ |
     1 |⬛ ⬛ ⬛ ⬛ ⬛ |
     5 |⬛ ⬛ ⬛ ⬛ ⬛ |
        ———————————————
       Lives: ❤️ ❤️ ❤️ ❤️ ❤️
       Hints: 💡💡💡💡💡


The progress bar ('Complete:') shows how many out of the total filled squares you have
actually filled.
Once it hits 100%, you win. Hints are consumed as you use them. When you make any wrong
action, a life is lost and if all of them are lost, you lose.

""")
    get_continue()
    print("""

~~~ Action Commands ~~~

The game runs by taking inputs from you. There are 3 types of actions you can take:
          Fill in, Cross out, Hint.

To fill in a square, you enter ‘F’ followed by the coordinates of the square in the
format row, column. For example, to fill in the square on row 3, column 5, you would
enter ‘F 3,5’. That would be the highlighted square in the following example:

            1
         2  1  2  2  1
         1  1  2  1  1
        ———————————————
     2 |⬛ ⬛ ⬛ ⬛ ⬛ |
  1  2 |⬛ ⬛ ⬛ ⬛ ⬛ |
  2  2 |⬛ ⬛ ⬛ ⬛ 🟥 |
     1 |⬛ ⬛ ⬛ ⬛ ⬛ |
     5 |⬛ ⬛ ⬛ ⬛ ⬛ |
        ———————————————
       Lives: ❤️ ❤️ ❤️ ❤️ ❤️
""")
    get_continue()
    print("""
If it is correct, as in the example above, the square will be filled in like below:

            1
         2  1  2  2  1
         1  1  2  1  1
        ———————————————
     2 |⬛ ⬛ ⬛ ⬛ ⬛ |
  1  2 |⬛ ⬛ ⬛ ⬛ ⬛ |
  2  2 |⬛ ⬛ ⬛ ⬛ ⬜ |
     1 |⬛ ⬛ ⬛ ⬛ ⬛ |
     5 |⬛ ⬛ ⬛ ⬛ ⬛ |
        ———————————————
       Lives: ❤️ ❤️ ❤️ ❤️ ❤️
""")
    get_continue()
    print("""
If it is wrong, the square will be crossed out and you will lose a life:

            1
         2  1  2  2
         1  1  2  1  1
        ———————————————
     2 |⬛ ⬛ ⬛ ⬛ ⬛ |
  1  2 |⬛ ⬛ ⬛ ⬛ ⬛ |
  2  1 |⬛ ⬛ ⬛ ⬛ ❌ |
     1 |⬛ ⬛ ⬛ ⬛ ⬛ |
     5 |⬛ ⬛ ⬛ ⬛ ⬛ |
        ———————————————
       Lives: ❤️ ❤️ ❤️ ❤️

""")
    get_continue()
    print("""
Crossing out squares works in the same way. To cross out a square, you enter ‘C’
followed by the coordinates of the square in the format row, column. To cross out the
square on row 3, column 3, you would enter ‘C 3,3’. That would be the red box in the
following example:

            1
         2  1  2  2  1
         1  1  2  1  1
        ———————————————
     2 |⬛ ⬛ ⬛ ⬛ ⬛ |
  1  2 |⬛ ⬛ ⬛ ⬛ ⬛ |
  2  2 |⬛ ⬛ 🟥 ⬛ ⬛ |
     1 |⬛ ⬛ ⬛ ⬛ ⬛ |
     5 |⬛ ⬛ ⬛ ⬛ ⬛ |
        ———————————————
       Lives: ❤️ ❤️ ❤️ ❤️ ❤️
""")
    get_continue()
    print("""
If it is correct, as in the example above, the square will be crossed
out like below:

            1
         2  1  2  2  1
         1  1  2  1  1
        ———————————————
     2 |⬛ ⬛ ⬛ ⬛ ⬛ |
  1  2 |⬛ ⬛ ⬛ ⬛ ⬛ |
  2  2 |⬛ ⬛ ❌ ⬛ ⬛ |
     1 |⬛ ⬛ ⬛ ⬛ ⬛ |
     5 |⬛ ⬛ ⬛ ⬛ ⬛ |
        ———————————————
       Lives: ❤️ ❤️ ❤️ ❤️ ❤️

""")
    get_continue()
    print("""
If it is wrong, the square will instead be filled in and you will lose
one life.

            1
         2  1  2  3  1
         1  1  2  1  1
        ———————————————
     2 |⬛ ⬛ ⬛ ⬛ ⬛ |
  1  2 |⬛ ⬛ ⬛ ⬛ ⬛ |
  3  1 |⬛ ⬛ ⬜ ⬛ ⬛ |
     1 |⬛ ⬛ ⬛ ⬛ ⬛ |
     5 |⬛ ⬛ ⬛ ⬛ ⬛ |
        ———————————————
       Lives: ❤️ ❤️ ❤️ ❤️

Remember that coordinates are always entered as:

row,column

For example:
1,1 = top-left square
3,5 = row 3, column 5

""")
    get_continue()
    print("""

~~~ Practice ~~~

Try to fill the final remaining filled square in the following nonogram.

            2
         2  2  4  5  4
        ———————————————
  1  1 |⬛ ⬜ ⬛ ⬜ ⬛ |
     4 |⬛ ⬜ ⬜ ⬜ ⬜ |
     3 |⬛ ⬛ ⬛ ⬜ ⬜ |
     5 |⬜ ⬜ ⬜ ⬜ ⬜ |
     5 |⬜ ⬜ ⬜ ⬜ ⬜ |
        ———————————————

Enter the command:
""")

    answer = input("Choice: ").strip().lower()

    if answer == "f 3,3":
        print("\nCorrect!\n")
    else:
        print("""
Incorrect.

The missing filled square is at row 3, column 3.

The correct command is:

F 3,3

'F' tells the game to fill the square, followed by its coordinates in
the format row,column.
""")

    get_continue()

    print("""
Now try to cross out the top-left square.

Enter the command:
""")

    answer = input("Choice: ").strip().lower()

    if answer == "c 1,1":
        print("\nCorrect!\n")
    else:
        print("""
Incorrect.

The top-left square should be crossed out.

The correct command is:

C 1,1
""")

    get_continue()

    print("""
Now use a hint on the square directly below it.

Enter the command:
""")

    answer = input("Choice: ").strip().lower()

    if answer == "h 2,1":
        print("\nCorrect!\n")
    else:
        print("""
Incorrect.

The correct command is:

H 2,1

Hints reveal whether the selected square should be filled or crossed
out without costing a life.
""")

    get_continue()

    print("""

~~~ Selecting Multiple Squares ~~~

You can also perform actions on an entire horizontal or vertical line of
squares at once. This is written in the format:

<Action> <row 1,column 1> <row 2,column 2>

For example:

F 2,1 2,5    Fill row 2 from column 1 to column 5.
C 3,1 5,1    Cross out column 1 from row 3 to row 5.
H 4,2 4,4    Use hints on row 4 from column 2 to column 4.

This only works horizontally or vertically. Diagonal selections are
not allowed.

If part of the selected line has already been filled or crossed out,
those squares will simply be skipped, leaving your previous work
untouched.

""")

    get_continue()

    print("""
Consider the following puzzle.

            2
         2  2  4  5  4
        ———————————————
  1  1 |⬛ ⬛ ⬛ ⬛ ⬛ |
     4 |⬛ ⬛ ⬛ ⬛ ⬛ |
     3 |⬛ ⬛ ⬛ ⬛ ⬛ |
     5 |⬛ ⬛ ⬛ ⬛ ⬛ |
     5 |⬛ ⬛ ⬛ ⬛ ⬛ |
        ———————————————

The clue for column 4 is 5.

Enter the command to fill the entire column:
""")

    answer = input("Choice: ").strip().lower()

    if answer == "f 1,4 5,4":
        print("\nCorrect!\n")
    else:
        print("""
Incorrect.

Since the clue is 5 and the board is only 5 squares high, every square
in column 4 must be filled.

The correct command is:

F 1,4 5,4
""")

    get_continue()

    print("""
Now fill the entire bottom row.

Enter the command:
""")

    answer = input("Choice: ").strip().lower()

    if answer == "f 5,1 5,5":
        print("\nCorrect!\n")
    else:
        print("""
Incorrect.

The correct command is:

F 5,1 5,5

The first coordinate marks where the line starts, while the second
marks where it ends.
""")

    get_continue()

    print("""
You are now ready to play!

Remember:
• F fills squares.
• C crosses out squares.
• H uses hints.
• GU gives up the current game.

Good luck and have fun solving!
""")

    get_continue()



def print_diff():
    print("""

~~~ Difficulty Selection ~~~

When starting a new game, you can choose from one of the preset difficulties
or create a Custom game.

Easy
-----
• Board Size: 5 × 5
• Filled Cell Density: 75%
• Lives: 5
• Hints: 5

Easy boards are small and contain many filled squares, making them the best
choice for new players.

Medium
-------
• Board Size: 10 × 10
• Filled Cell Density: 60%
• Lives: 3
• Hints: 3

Medium boards require more logical deduction while still providing a few
mistakes and hints.

Hard
-----
• Board Size: 15 × 15
• Filled Cell Density: 45%
• Lives: 1
• Hints: 1

Hard boards are much larger and contain fewer filled squares, making the clues
more difficult to interpret. You only have one life and one hint.

Custom
------
If you choose Custom difficulty, you can choose your own:
• Board size
• Filled cell density
• Number of lives
• Number of hints

This lets you create anything from a relaxing practice puzzle to an extremely
challenging game.

""")
    get_continue()



def print_analytics():
    print("""

~~~ Game Analytics ~~~

After every game (except custom games), the result is automatically recorded and added to your
personal statistics.

The analytics are grouped by difficulty and include:

• Games
    The total number of games played.

• Wins
    Games completed successfully.

• Losses
    Games lost by running out of lives.

• Gave Up
    Games ended using the 'GU' command.

• Win Rate
    The percentage of games won.

• Average Progress
    The average percentage of the puzzle completed before the game ended.

• Average Hints Used
    The average number of hints used per game.

• Average Lives Lost
    The average number of lives lost per game.

These statistics let you compare your performance across different
difficulties and track your improvement over time.

""")
    get_continue()



def print_quick_start():
    print("""

~~~ Quick Start ~~~

Goal
----
Fill every square that belongs in the hidden picture using the row and
column clues.

Basic Commands
--------------
F row,col    Fill a cell
C row,col    Cross out a cell
H row,col    Use a hint
GU           Give up

You can also select a line of cells:

F 1,1 5,1

This applies the action from the first coordinate to the second,
automatically skipping cells that have already been filled or crossed out.
It works both horizontally and vertically.

Win
---
Fill every correct square.

Lose
----
Run out of lives.

Coordinates are always entered as:
    row,column

""")
    get_continue()
