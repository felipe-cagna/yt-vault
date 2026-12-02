import os
import dotenv
import sqlite3


def select_all():
    """Select all query"""
    query = con.execute("SELECT * FROM movies")
    return query.fetchall()


# Connect to db
dotenv.load_dotenv()
db_name = os.getenv("DATABASE_TEST")
con = sqlite3.connect(db_name)

# Create table on db
con.execute("""CREATE TABLE IF NOT EXISTS
            movies(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                year INTEGER,
                title TEXT
            )""")

print("\n==================== Select after CREATE table ====================")
for i in select_all(): print(i)

# Insert
movies = [
    (1500, "shapidoyfurioso"),
    (1700, "piratasdelcaribe")
]
cur = con.executemany("INSERT INTO movies (year, title) VALUES (?,?)",
                      movies
                      )
print(cur.rowcount)

print("\n==================== Select after UPDATE table ====================")
for i in select_all(): print(i)

query = con.execute("SELECT * FROM movies WHERE id=1")
print(query.fetchone())

# UPDATE
con.execute("""
    UPDATE movies
    SET year=2004
    WHERE id=1 
""")

con.execute("""
    UPDATE movies
    SET year=2003
    WHERE title="piratasdelcaribe" 
""")

print("\n==================== Select after UPDATE table ====================")
for i in select_all(): print(i)

# Delete
con.execute("""
    DELETE FROM movies
    WHERE id=2
""")

print("\n==================== Select after DELETE table ====================")
for i in select_all(): print(i)

# Cerrar conexión
con.close()
