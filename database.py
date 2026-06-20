
import sqlite3


def init_db():

    conn = sqlite3.connect("system.db")

    cursor = conn.cursor()

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS system_stats(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        cpu REAL,

        ram REAL,

        disk REAL,

        sent REAL,

        recv REAL,

        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP

    )

    """)

    conn.commit()
    conn.close()


def insert_stats(cpu, ram, disk, sent, recv):

    conn = sqlite3.connect("system.db")

    cursor = conn.cursor()

    cursor.execute("""

    INSERT INTO system_stats(cpu, ram, disk, sent, recv)

    VALUES (?, ?, ?, ?, ?)

    """, (cpu, ram, disk, sent, recv))

    conn.commit()
    conn.close()


def get_history():

    conn = sqlite3.connect("system.db")

    cursor = conn.cursor()

    cursor.execute("""

    SELECT cpu, ram, disk

    FROM system_stats

    ORDER BY id DESC

    LIMIT 20

    """)

    rows = cursor.fetchall()

    conn.close()

    rows.reverse()

    return rows

