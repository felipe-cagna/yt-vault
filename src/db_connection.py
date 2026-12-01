import os
import dotenv
import sqlite3
from pathlib import Path
from sqlite3 import Connection

dotenv.load_dotenv()
DB_NAME = str(os.getenv("DATABASE"))
DB_PATH = Path(__file__).resolve().parents[2] / DB_NAME


class DBConnector:
    def __init__(self):
        self.__db_connection__ = sqlite3.connect(DB_PATH)

    def get_conn(self) -> Connection:
        return self.__db_connection__
