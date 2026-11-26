# main.py
# Главное меню приложения ZayPlay
from models import Game
import logic

# Ввод числа с проверкой
def ask_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            if number < 0:
                print("Число не может быть отрицательным!")
                continue
            return number

        except ValueError:
            print("Ошибка! Введите число.")

# Ввод целого числа
def ask_integer(prompt):
    while True:
        try:
            return int(input(prompt))

        except ValueError:
            print("Ошибка! Введите целое число.")

# Вывод главного меню
def print_menu():
    print("\n" + "=" * 40)
    print("           ZAYPLAY")
    print("       Игровая библиотека")
    print("=" * 40)
    print("1 — Показать все игры")
    print("2 — Добавить игру")
    print("3 — Найти игру")
    print("4 — Отметить игру пройденной")
    print("5 — Удалить игру")
    print("6 — Статистика")
    print("7 — Сортировать игры")
    print("8 — Экспортировать коллекцию в файл")
    print("0 — Сохранить и выйти")
    print("=" * 40)

# Показ всех игр
def show_games(games):
    if not games:
        print("\nКоллекция пока пуста.")
        return

    print("\nМОЯ ИГРОВАЯ КОЛЛЕКЦИЯ")

    for i, game in enumerate(games, start=1):
        print(f"{i}. {game}")

# Добавление новой игры
def add_new_game(games):
    print("\nДОБАВЛЕНИЕ ИГРЫ")

    title = input("Название игры: ").strip()

    if not title:
        print("Название не может быть пустым!")
        return

    platform = input("Платформа (PC, PlayStation, Xbox): ").strip()

    if not platform:
        print("Платформа не может быть пустой!")
        return

    genre = input("Жанр игры: ").strip()

    if not genre:
        print("Жанр не может быть пустым!")
        return

    hours = ask_number("Количество часов: ")

    while True:
        rating = ask_number("Оценка от 0 до 10: ")

        if rating <= 10:
            break

        print("Оценка не может быть больше 10!")

    game = Game(title, platform, genre, hours, rating)

    logic.add_game(games, game)
    logic.save_all(games)

    print("Игра успешно добавлена!")

# Поиск игры
def search_game(games):
    if not games:
        print("\nКоллекция пуста.")
        return

    title = input("\nВведите название игры: ").strip()

    if not title:
        print("Введите название для поиска.")
        return

    found = logic.find_games(games, title)

    if found:
        print("\nРезультаты поиска:")
        for game in found:
            print(game)
    else:
        print("Игра не найдена.")

# Отметка игры как пройденной
def complete_game(games):
    if not games:
        print("\nКоллекция пуста.")
        return
    show_games(games)

    number = ask_integer("\nВведите номер игры: ")

    if 1 <= number <= len(games):
        games[number - 1].mark_completed()
        logic.save_all(games)
        print("Игра отмечена как пройденная!")
    else:
        print("Игры с таким номером нет.")

# Удаление игры
def remove_game(games):
    if not games:
        print("\nКоллекция пуста.")
        return
    show_games(games)

    number = ask_integer("\nВведите номер игры для удаления: ")

    if logic.delete_game(games, number - 1):
        logic.save_all(games)
        print("Игра успешно удалена!")
    else:
        print("Неверный номер игры.")

# Вывод статистики
def show_statistics(games):
    stats = logic.get_statistics(games)

    print("\n" + "=" * 35)
    print("          СТАТИСТИКА")
    print("=" * 35)

    print(f"Всего игр: {stats['total_games']}")
    print(f"Пройдено игр: {stats['completed_games']}")
    print(f"Общее игровое время: {stats['total_hours']} ч.")
    print(f"Средняя оценка: {stats['average_rating']:.1f}/10")

    print("=" * 35)

# Запуск программы
def main():
    games = logic.load_all()
    print("Добро пожаловать в ZayPlay!")

    while True:
        print_menu()
        choice = input("Выберите действие: ").strip()

        if choice == "1":
            show_games(games)
        elif choice == "2":
            add_new_game(games)
        elif choice == "3":
            search_game(games)
        elif choice == "4":
            complete_game(games)
        elif choice == "5":
            remove_game(games)
        elif choice == "6":
            show_statistics(games)
        elif choice == "7":
            print("\nСОРТИРОВКА ИГР")
            print("1 — По названию")
            print("2 — По количеству часов")
            print("3 — По оценке")

            sort_choice = input("Выберите способ сортировки: ")

            if sort_choice == "1":
                sorted_games = logic.sort_games(games, "title")
            elif sort_choice == "2":
                sorted_games = logic.sort_games(games, "hours")
            elif sort_choice == "3":
                sorted_games = logic.sort_games(games, "rating")
            else:
                print("Неверный пункт сортировки.")
                continue

            print("\nОТСОРТИРОВАННАЯ КОЛЛЕКЦИЯ")
            for i, game in enumerate(sorted_games, start=1):
                print(f"{i}. {game}")

        elif choice == "8":
            logic.export_games(games)
            print("Коллекция экспортирована в games_report.txt!")
        elif choice == "0":
            logic.save_all(games)
            print("\nДанные сохранены. До свидания!")
            break
        else:
            print("Такого пункта меню нет. Попробуйте снова.")

if __name__ == "__main__":
    main()