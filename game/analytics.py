import json
import os

def save_game(result, board, file_path="game/data/analytics.json"):
    game_data = {
        "result": result,
        "difficulty": board.difficulty.level,
        "size": board.size,
        "hints_used": board.difficulty.hints - board.hints_left,
        "lives_lost": board.difficulty.lives - board.lives_left,
        "progress": board.progress
    }

    if os.path.exists(file_path):
        with open(file_path, "r") as file:
            try:
                data = json.load(file)
            except:
                data = []
    else:
        data = []

    data.append(game_data)

    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)


def load_games(file_path="game/data/analytics.json"):
    if not os.path.exists(file_path):
        return []

    with open(file_path, "r") as file:
        try:
            return json.load(file)
        except:
            return []


def calculate_stats(games):
    stats = {}

    for g in games:
        diff = g['difficulty']

        if diff not in stats:
            stats[diff] = {
                "total": 0,
                "wins": 0,
                "losses": 0,
                "gave_up": 0,
                "progress_sum": 0,
                "hints_used_sum": 0,
                "lives_lost_sum": 0
            }

        stats[diff]["total"] += 1
        stats[diff]["progress_sum"] += g["progress"]

        # Calculate hints used & lives lost
        hints_used = g.get("hints_used", 0)
        lives_lost = g.get("lives_lost", 0)

        stats[diff]["hints_used_sum"] += hints_used
        stats[diff]["lives_lost_sum"] += lives_lost

        if g["result"] == 1:
            stats[diff]["wins"] += 1
        elif g["result"] == 2:
            stats[diff]["gave_up"] += 1
        elif g["result"] == 3:
            stats[diff]["losses"] += 1

    return stats


def show_stats():
    games = load_games()

    if not games:
        print("No data available.")
        return

    stats = calculate_stats(games)

    # Print results
    for diff, data in stats.items():
        total = data["total"]

        avg_progress = data["progress_sum"] / total
        avg_hints = data["hints_used_sum"] / total
        avg_lives = data["lives_lost_sum"] / total
        win_rate = (data["wins"] / total) * 100

        print(f"\n{diff}:")
        print(f"  Games: {total}")
        print(f"  Wins: {data['wins']}")
        print(f"  Losses: {data['losses']}")
        print(f"  Gave up: {data['gave_up']}")
        print(f"  Win Rate: {win_rate:.1f}%")
        print(f"  Avg Progress: {avg_progress:.1f}%")
        print(f"  Avg Hints Used: {avg_hints:.1f}")
        print(f"  Avg Lives Lost: {avg_lives:.1f}")


def clear_data(file_path = "game/data/analytics.json"):
    confirm = input("Are you sure you want to clear all data? (Y/N): ").lower().strip()
    if confirm == 'n':
        return
    elif confirm == 'y':
        if not os.path.exists(file_path):
            print("No data available.")
            return

        with open(file_path, "w") as file:
            file.write("[]")

        print("Data cleared.")
        return
    else:
        print("Invalid confirmation. Data wasn't cleared.")
        return

