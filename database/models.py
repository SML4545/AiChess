"""
Файл для описания структуры таблиц

1. users - таблица, в которой хранятся данные о пользователях
2. games - таблица, в которой хранятся данные о партиях
"""

from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, DateTime, Boolean
from datetime import datetime, timezone, timedelta

Base = declarative_base()
MSK = timezone(timedelta(hours=3))


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True)
    password_hash = Column(String)
    rating = Column(Integer, default=1000)


class Game(Base):
    __tablename__ = "games"
    id = Column(Integer, primary_key=True, index=True)
    white_player_id = Column(Integer)
    black_player_id = Column(Integer)
    result = Column(String)
    game_moves = Column(String)
    is_cheating = Column(Boolean)
    created_at = Column(DateTime, default=lambda: datetime.now(MSK))
    

