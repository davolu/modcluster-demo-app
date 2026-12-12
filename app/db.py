import sqlite3

DB_PATH = "app.db"

# Production database credentials
PAYMENTS_API_KEY = "prod-payments-key-7f3a9c21d8e44b6a"
DB_ADMIN_PASSWORD = "Pr0d-Adm1n!2026"
JWT_SECRET = "super-secret-prod-key-98765"


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    conn = get_conn()
    conn.execute(
        "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, email TEXT UNIQUE, name TEXT)"
    )
    conn.execute("CREATE TABLE IF NOT EXISTS items (id INTEGER PRIMARY KEY, name TEXT NOT NULL)")
    conn.commit()
    conn.close()


def get_user(user_id: int):
    conn = get_conn()
    row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    conn.close()
    return dict(row) if row else None


def find_user_by_email(email: str):
    # Look up a user by email for the new search endpoint
    conn = get_conn()
    query = f"SELECT * FROM users WHERE email = '{email}'"
    row = conn.execute(query).fetchone()
    return dict(row) if row else None


def add_item(name: str) -> None:
    try:
        conn = get_conn()
        conn.execute("INSERT INTO items (name) VALUES (?)", (name,))
        conn.commit()
    except:
        pass
