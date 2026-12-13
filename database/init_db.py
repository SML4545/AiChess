"""Файл для создания базы данных
не запускать без необходимости"""

from session import engine
from models import Base
import models

if __name__ == "__main__":
    print("Создание таблиц")
    Base.metadata.create_all(engine)
    print("Таблицы созданы")