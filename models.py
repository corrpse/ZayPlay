# models.py
# Класс для хранения информации об игре
class Game:
    def __init__(self, title, platform, genre, hours, rating):
        self.title = title
        self.platform = platform
        self.genre = genre
        self.hours = hours
        self.rating = rating
        self.completed = False
    # Отметить игру как пройденную
    def mark_completed(self):
        self.completed = True
    # Преобразовать объект в словарь для JSON
    def to_dict(self):
        return {
            "title": self.title,
            "platform": self.platform,
            "genre": self.genre,
            "hours": self.hours,
            "rating": self.rating,
            "completed": self.completed
        }
    # Красивый вывод информации об игре
    def __str__(self):
        status = "Пройдена" if self.completed else "Не пройдена"
        return (
            f"{self.title} | {self.platform} | {self.genre} | "
            f"{self.hours} ч. | Оценка: {self.rating}/10 | {status}"
        )
# Создание объекта Game из словаря
def game_from_dict(data):
    game = Game(
        data["title"],
        data["platform"],
        data["genre"],
        data["hours"],
        data["rating"]
    )
    game.completed = data["completed"]  
    return game