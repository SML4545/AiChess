from sqlalchemy.orm import Session
from database.session import engine
from database.models import Game


def create_new_game():
    """ Создаём пустую игру в таблице games и возвращаем её id"""
    with Session(engine) as session:
        new_game = Game()  # строка из таблицы Game
        session.add(new_game)  # Добавили запрос на добавление строки в ожидание
        session.commit()  # Выполнили все запросы
        session.refresh(new_game)  # Подтянули из бд строку new_game и изменили атрибуты new_game
        return new_game.id


def save_game_state(game_id: int, fen: str, result: str = None):
    """Обновляет состояние партии в базу данных"""
    with Session(engine) as session:
        game = session.get(Game, game_id)
        if type(game) is Game:
            game.game_moves = fen
            if result:
                game.result = result
            session.commit()
