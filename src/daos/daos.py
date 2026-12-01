from sqlite3 import Connection


def __get_fields_string__(fields) -> str:
    field_string = ""
    for field in fields:
        field_string += field + ","
    return field_string.rstrip(',')


def __get_values_string__(dto_list) -> str:
    return str("?," * len(dto_list[0].keys())).rstrip(',')


class Dao:
    def __init__(self, db_connection: Connection, dto):
        self.conn = db_connection
        self.dto: str = dto

    def create(self, dto_list: list[dict]) -> None:
        field_string: str = __get_fields_string__(list(dto_list[0].keys()))
        values_string: str = __get_values_string__(dto_list)

        self.conn.execute(
            f"""
            INSERT INTO {self.dto} ({field_string}) VALUES({values_string})
            """,
            dto_list
        )

    def get_by_id(self, dto_id: str) -> None:
        """Queries database for data using external(YouTube) id.
        Different than internal uuid"""
        self.conn.execute(
            f"""
            SELECT * FROM {self.dto}
            WHERE id?{dto_id}
            """
        )

    def get_by_title(self, title: str) -> None:
        self.conn.execute(
            f"""
            SELECT * FROM {self.dto}
            WHERE title LIKE {title}
            """
        )

    def update(self, field: str, dto_id: str, value: str) -> None:
        self.conn.execute(
            f"""
            UPDATE {self.dto}
            SET {field}={value}
            WHERE id={dto_id}
            """
        )

    def delete(self, dto_id: str) -> None:
        self.conn.execute(
            f"""
            DELETE FROM {self.dto}
            WHERE id={dto_id}
            """
        )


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
