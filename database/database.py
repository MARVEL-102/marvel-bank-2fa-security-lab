import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

DATABASE = "users.db"


def get_connection():
    return sqlite3.connect(DATABASE)


def initialize_database():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    cursor.execute(
        "SELECT id FROM users WHERE username = ?",
        ("marvel",)
    )

    if cursor.fetchone() is None:
        password_hash = generate_password_hash("Password123")

        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            ("marvel", password_hash)
        )

    connection.commit()
    connection.close()


def verify_user(username, password):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT password FROM users WHERE username = ?",
        (username,)
    )

    result = cursor.fetchone()
    connection.close()

    if result and check_password_hash(result[0], password):
        return True

    return False
