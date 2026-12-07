import pytest
import json
from game.analytics import load_games, calculate_stats, clear_data, save_game
from game.difficulty import get_difficulty, get_default_difficulty, set_size, set_density, set_lives, set_hints, Difficulty
from game.gameboard import Board
from game.generate import generate_values, generate_horizontal_hints, generate_vertical_hints
import game.howtoplay as howtoplay
from unittest.mock import Mock



#---------------------------------------------------
# run_nonogram() tests
#---------------------------------------------------

def test_run_nonogram():
    ...


# gameboard.py tests

def test_create_empty_board():
    board = Board.__new__(Board)
    board.size = 5
    result = board.create_empty_board()

    assert result == [
        [2, 2, 2, 2, 2],
        [2, 2, 2, 2, 2],
        [2, 2, 2, 2, 2],
        [2, 2, 2, 2, 2],
        [2, 2, 2, 2, 2]
    ]


def test_run_menu(monkeypatch):
    board = Board.__new__(Board)
    board.size = 5
    board.new_board = [
        [2, 2, 2, 2, 2],
        [2, 2, 2, 2, 2],
        [2, 2, 2, 2, 2],
        [2, 2, 2, 2, 2],
        [2, 2, 2, 2, 2]
    ]

    inputs = iter(["F 2,3"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    assert board.run_menu() == ['f', [1,2]]


def test_check_fill():
    board = Board.__new__(Board)
    board.board = [[1,0], [0,1]]
    board.new_board = [[2,2], [2,2]]
    board.lives_left = 3

    assert board.check_fill([0,0]) == 1
    assert board.check_fill([0,1]) == 0

    assert board.new_board[0][0] == 1
    assert board.new_board[0][1] == 0

    assert board.lives_left == 2


def test_check_cross():
    board = Board.__new__(Board)
    board.board = [[1,0], [0,1]]
    board.new_board = [[2,2], [2,2]]
    board.lives_left = 3

    assert board.check_cross([0,1]) == 1
    assert board.check_cross([0,0]) == 0

    assert board.new_board[0][0] == 1
    assert board.new_board[0][1] == 0

    assert board.lives_left == 2


def test_get_hint():
    board = Board.__new__(Board)
    board.board = [[1,0], [0,1]]
    board.new_board = [[2,2], [2,2]]
    board.hints_left = 2

    board.get_hint([0,0])

    assert board.new_board[0][0] == 1
    assert board.hints_left == 1

    board.get_hint([0,1])

    assert board.new_board[0][1] == 0
    assert board.hints_left == 0


def test_get_progress():
    board = Board.__new__(Board)
    board.size = 3
    board.board = [
        [1,1,0],
        [1,0,0],
        [0,0,0]
    ]

    board.new_board = [
        [1,2,0],
        [1,2,2],
        [2,2,2]
    ]
    assert board.check_progress() == 66

    board.new_board = [
        [1,1,0],
        [1,0,0],
        [0,0,0]
    ]
    assert board.check_progress() == 100


# generate.py tests

def test_generate_values():
    difficulty = Difficulty('Easy', 5, 0.75, 5, 5)
    board = generate_values(difficulty)

    assert len(board) == 5
    for row in board:
        assert len(row) == 5
        for cell in row:
            assert cell in [0, 1]


def test_generate_horizontal_hints():
    board = [
        [1, 1, 0, 1, 1],
        [0, 1, 1, 1, 0],
        [0, 0, 0, 0, 0],
        [1, 1, 1, 1, 1],
        [1, 0, 1, 0, 1]
    ]
    results = generate_horizontal_hints(board)
    assert results == [[2, 2], [3], [0], [5], [1, 1, 1]]


def test_generate_vertical_hints():
    board = [
        [1, 1, 0, 1, 1],
        [0, 1, 1, 1, 0],
        [0, 0, 0, 0, 1],
        [1, 1, 1, 1, 0],
        [1, 0, 1, 0, 1]
    ]
    results = generate_vertical_hints(board)
    assert results == [[1, 2], [2, 1], [1, 2], [2, 1], [1, 1, 1]]



#---------------------------------------------------
# change_difficulty() tests
#---------------------------------------------------

def test_get_difficulty():
    diff = get_difficulty('2')
    assert diff.level == "Medium"
    assert diff.size == 10
    assert diff.density == 0.60
    assert diff.lives == 3
    assert diff.hints == 3

    try:
        diff = get_difficulty('4')
        assert False
    except ValueError:
        assert True


def test_get_default_difficulty():
    diff = get_default_difficulty()
    assert diff.level == "Easy"
    assert diff.size == 5
    assert diff.density == 0.75
    assert diff.lives == 5
    assert diff.hints == 5

def test_set_size(monkeypatch):
    inputs = iter(['ten', '3', '26', '-10', '10'])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    assert set_size() == 10

def test_set_density(monkeypatch):
    inputs = iter(['ten', '19', '91', '-10', '50'])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    assert set_density() == 50

def test_set_lives(monkeypatch):
    inputs = iter(['ten', '900', '-10', '0'])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    assert set_lives() == 0

def test_set_hints(monkeypatch):
    inputs = iter(['ten', '900', '-10', '500'])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    assert set_hints() == 500



#---------------------------------------------------
# view_analytics() tests
#---------------------------------------------------

def test_load_games():
    assert load_games("non.json") == []
    assert load_games("game/data/test_invalid_analytics.json") == []

    expect = [{
            "result": 1,
            "difficulty": "Easy",
            "size": 5,
            "hints_used": 2,
            "lives_lost": 1,
            "progress": 100
        }]
    assert load_games("game/data/test_analytics.json") == expect


def test_calculate_stats():
    games = [
        {
            "difficulty": "Easy",
            "result": 1,
            "progress": 100,
            "hints_used": 2,
            "lives_lost": 1
        },
        {
            "difficulty": "Easy",
            "result": 3,
            "progress": 60,
            "hints_used": 1,
            "lives_lost": 5
        }
    ]

    stats = calculate_stats(games)

    assert stats["Easy"]["total"] == 2
    assert stats["Easy"]["wins"] == 1
    assert stats["Easy"]["losses"] == 1
    assert stats["Easy"]["gave_up"] == 0
    assert stats["Easy"]["progress_sum"] == 160
    assert stats["Easy"]["hints_used_sum"] == 3
    assert stats["Easy"]["lives_lost_sum"] == 6


def test_clear_data(tmp_path, monkeypatch):
    file = tmp_path / "analytics.json"
    file.write_text('[{"result": 1}]')
    monkeypatch.setattr("builtins.input", lambda _: "y")
    clear_data(file)
    assert file.read_text() == "[]"


class DummyDifficulty:
    level = "Easy"
    hints = 5
    lives = 5
class DummyBoard:
    difficulty = DummyDifficulty()
    size = 5
    hints_left = 3
    lives_left = 4
    progress = 80

def test_save_game(tmp_path):
    file = tmp_path / "analytics.json"
    board = DummyBoard()

    save_game(1, board, file)
    data = json.loads(file.read_text())
    assert data == [{
        "result": 1,
        "difficulty": "Easy",
        "size": 5,
        "hints_used": 2,
        "lives_lost": 1,
        "progress": 80
    }]

    save_game(2, board, file)
    data = json.loads(file.read_text())
    assert len(data) == 2
    assert data[0]["result"] == 1
    assert data[1]["result"] == 2



#---------------------------------------------------
# menu() tests
#---------------------------------------------------

def test_menu():
    ...


def test_how_to_play(monkeypatch):
    inputs = iter(["1", "2", "3", "4", "invalid", "0"])
    monkeypatch.setattr("builtins.input", lambda *args: next(inputs))

    monkeypatch.setattr(howtoplay, "print_quick_start", Mock())
    monkeypatch.setattr(howtoplay, "print_htp", Mock())
    monkeypatch.setattr(howtoplay, "print_diff", Mock())
    monkeypatch.setattr(howtoplay, "print_analytics", Mock())

    howtoplay.how_to_play()

    howtoplay.print_quick_start.assert_called_once()
    howtoplay.print_htp.assert_called_once()
    howtoplay.print_diff.assert_called_once()
    howtoplay.print_analytics.assert_called_once()


def test_get_continue(monkeypatch):
    inputs = iter(["hello", "something", ""])
    monkeypatch.setattr("builtins.input", lambda *args: next(inputs))

    howtoplay.get_continue()
