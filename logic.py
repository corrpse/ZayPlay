# logic.py
# Функции для обработки данных программы
import json
import os
import shutil
from models import Game, game_from_dict

FILE_NAME = "data.json"

# Добавление игры в коллекцию
def add_game(games, game):
    games.append(game)

# Сохранение всех игр в JSON
def save_all(games):
    if os.path.exists(FILE_NAME):
        shutil.copy(FILE_NAME, "data_backup.json")

    data = []
    for game in games:
        data.append(game.to_dict())

    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

# Загрузка игр из JSON
def load_all():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []
    games = []
    for item in data:
        games.append(game_from_dict(item))
    return games

# Поиск игры по названию
def find_games(games, title):
    found = []
    for game in games:
        if title.lower() in game.title.lower():
            found.append(game)
    return found

# Удаление игры по номеру
def delete_game(games, index):
    if 0 <= index < len(games):
        del games[index]
        return True
    return False

# Подсчёт статистики
def get_statistics(games):
    total_games = len(games)
    completed_games = 0
    total_hours = 0
    total_rating = 0
    for game in games:
        if game.completed:
            completed_games += 1
        total_hours += game.hours
        total_rating += game.rating
    if total_games > 0:
        average_rating = total_rating / total_games
    else:
        average_rating = 0
    return {
        "total_games": total_games,
        "completed_games": completed_games,
        "total_hours": total_hours,
        "average_rating": average_rating
    }

def sort_games(games, field):
    if field == "title":
        return sorted(games, key=lambda game: game.title.lower())
    elif field == "hours":
        return sorted(games, key=lambda game: game.hours)
    elif field == "rating":
        return sorted(games, key=lambda game: game.rating)

    return games

def export_games(games):
    with open("games_report.txt", "w", encoding="utf-8") as file:
        file.write("МОЯ ИГРОВАЯ КОЛЛЕКЦИЯ ZAYPLAY\n")
        file.write("=" * 40 + "\n\n")

        for i, game in enumerate(games, start=1):
            file.write(f"{i}. {game}\n")

        file.write("\n")

        stats = get_statistics(games)
        file.write("СТАТИСТИКА\n")
        file.write(f"Всего игр: {stats['total_games']}\n")
        file.write(f"Пройдено игр: {stats['completed_games']}\n")
        file.write(f"Общее игровое время: {stats['total_hours']} ч.\n")
        file.write(f"Средняя оценка: {stats['average_rating']:.1f}/10\n")