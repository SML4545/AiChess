from sqlalchemy.orm import Session
from database.session import engine
from database.models import Game, User

from sqlalchemy.exc import IntegrityError
from sqlalchemy import select


def add_user(username, password_hash):
    with Session(engine) as session:
        user = User()
        user.username = username
        user.password_hash = password_hash
        session.add(user)
        try:
            session.commit()
            session.refresh(user)
            return user
        except IntegrityError:
            session.rollback()
            return None
        

def get_user(username, password_hash):
    with Session(engine) as session:
        # Формируем sql запрос на поиск пользователя
        stmt = select(User).where(User.username == username)
        # выполняем запрос и получаем данные
        user = session.scalar(stmt)

        if user is None or user.password_hash != password_hash:
            return None
        return user






