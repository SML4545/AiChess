"""Файл для создания базы данных
не запускать без необходимости"""

from database.session import engine
from database.models import Base
import database.models

if __name__ == "__main__":
    print("Создание таблиц")
    Base.metadata.create_all(engine)
    print("Таблицы созданы")