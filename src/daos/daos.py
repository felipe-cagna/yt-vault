from sqlite3 import Connection
from typing import Any
from unittest import result


def __get_fields_string__(fields) -> str:
    field_string = ""
    for field in fields:
        field_string += field + ","
    return field_string.rstrip(',')


def __get_values_string__(dto_list) -> str:
    return str("?," * len(dto_list[0].keys())).rstrip(',')


def __get_value_tuples__(dto_list: list[dict]) -> str:
    values = list()
    for line in dto_list:
        values.append(tuple(line.values()))
    return values


class Dao:
    def __init__(self, db_connection: Connection, dto):
        self.cursor = db_connection.cursor()
        self.dto: str = dto

    def create(self, dto_list: list[dict]) -> None:
        field_string: str = __get_fields_string__(list(dto_list[0].keys()))
        values_string: str = __get_values_string__(dto_list)
        query = f"INSERT INTO {self.dto} ({field_string}) VALUES({values_string})"

        self.cursor.executemany(query, __get_value_tuples__(dto_list))

    def get_all(self):
        query = f"SELECT * FROM {self.dto}"

        query_result = self.cursor.execute(query)
        return query_result.fetchall()

    def get_by_id(self, dto_id: str) -> Any:
        """Queries database for data using external(YouTube) id.
        Different than internal uuid"""
        query = f"SELECT * FROM {self.dto} WHERE {self.dto}_id='{dto_id}'"

        query_result = self.cursor.execute(query)
        return query_result.fetchone()

    def get_by_title(self, title: str) -> list[Any]:
        query = f"SELECT * FROM {self.dto} WHERE title LIKE {title}"

        query_result = self.cursor.execute(query)
        return query_result.fetchall()

    def update(self, field: str, dto_id: str, value: str) -> None:
        query = f"UPDATE {self.dto} SET {field}={value} WHERE id={dto_id}"

        self.cursor.execute(query)

    def delete(self, dto_id: str) -> None:
        query = f"DELETE FROM {self.dto} WHERE id={dto_id}"

        self.cursor.execute(query)


class ChannelDao(Dao):
    def __init__(self, db_connection: Connection):
        super().__init__(db_connection, "channel")


class PlaylistDao(Dao):
    def __init__(self, db_connection: Connection):
        super().__init__(db_connection, "playlist")


class PlaylistItemDao(Dao):
    def __init__(self, db_connection: Connection):
        super().__init__(db_connection, "playlist_item")


class SubscriptionDao(Dao):
    def __init__(self, db_connection: Connection):
        super().__init__(db_connection, "subscription")


class VideoCategoryDao(Dao):
    def __init__(self, db_connection: Connection):
        super().__init__(db_connection, "video_category")


class VideoDao(Dao):
    def __init__(self, db_connection: Connection):
        super().__init__(db_connection, "video")
