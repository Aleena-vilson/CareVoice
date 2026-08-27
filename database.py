import sqlite3
from datetime import datetime

DB_NAME = "carevoice.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS medications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            time TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Pending',
            date_taken TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            alert_type TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def add_default_medications():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM medications")
    count = cursor.fetchone()[0]

    if count == 0:
        medicines = [
            ("Morning Tablet", "09:00", "Pending"),
            ("Diabetes Tablet", "14:00", "Pending"),
            ("Evening Tablet", "20:00", "Pending")
        ]

        cursor.executemany(
            "INSERT INTO medications (name, time, status) VALUES (?, ?, ?)",
            medicines
        )

    conn.commit()
    conn.close()


def get_medications():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, name, time, status, date_taken
        FROM medications
        ORDER BY time
    """)

    medicines = cursor.fetchall()

    conn.close()

    return medicines


def mark_medicine_taken(medicine_id):
    conn = get_connection()
    cursor = conn.cursor()

    taken_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        UPDATE medications
        SET status = 'Taken',
            date_taken = ?
        WHERE id = ?
    """, (taken_time, medicine_id))

    conn.commit()
    conn.close()


def save_alert(alert_type):
    conn = get_connection()
    cursor = conn.cursor()

    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO alerts (alert_type, created_at)
        VALUES (?, ?)
    """, (alert_type, created_at))

    conn.commit()
    conn.close()