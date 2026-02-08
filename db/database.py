import sqlite3

DB_NAME = "scheduler.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS preferences (
        id INTEGER PRIMARY KEY,
        calendar_view TEXT,
        email TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS assignments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        due TEXT,
        priority TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS semester_templates (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        semester TEXT,
        title TEXT,
        start_time TEXT,
        end_time TEXT
    )
    """)

    conn.commit()
    conn.close()
