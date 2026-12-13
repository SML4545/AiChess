import os
import sqlalchemy as db
from sqlalchemy.orm import declarative_base
from dotenv import load_dotenv


# Загружаем секретные данные в файле .env в память
load_dotenv()

# Создали ссылку с параметрами для соединения
db_url = db.URL.create(
    drivername = "postgresql+psycopg",
    host = os.getenv("host"),
    port = os.getenv("port"),
    database = os.getenv("dbname"),
    username = os.getenv("username"),
    password = os.getenv("password")
)

# Создаём движок для будущего создания сессий с бд.
engine = db.create_engine(db_url)

