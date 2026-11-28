import sqlite3
from contextlib import closing
from database.init_db import database_file

def add_user(input_user : dict) -> bool:
    try:
        conn = sqlite3.connect(database_file)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO users (username, password) VALUES (?, ?)''', 
            (input_user["username"], input_user["password"])
        )

        conn.commit()
        return True
    except sqlite3.IntegrityError:
        conn.rollback()
        return False
    finally:
        conn.close()

def get_user(username : str) -> dict | None:
    with closing(sqlite3.connect(database_file)) as conn:
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute('''
            SELECT id, username, password FROM users WHERE username = ?
        ''', (username, )
        )
        user_row = cursor.fetchone()
        conn.commit()

        return dict(user_row) if user_row else None