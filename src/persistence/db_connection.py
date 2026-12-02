import os
import dotenv
import sqlite3
from pathlib import Path
from sqlite3 import Connection

dotenv.load_dotenv()
DB_NAME = str(os.getenv("DATABASE_TEST"))
DB_PATH = Path(__file__).resolve().parent / DB_NAME


class DBConnector:
    def __init__(self):
        self.__db_connection__ = sqlite3.connect(DB_PATH)

    def get_conn(self) -> Connection:
        return self.__db_connection__

    def setup_tables(self):
        ...

    def __create_table__(self, script_path):
        query = ""
        with open(script_path, mode="r+", encoding='utf-8') as script:
            for line in script.readlines():
                query += line
        self.__db_connection__.executescript(query)
