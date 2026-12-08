import sqlite3
from pathlib import Path

# Store BENEATH's database inside the project's DATA folder.
DB_PATH = Path(__file__).parent.parent / "DATA" / "app.db"


def connect_database(path=DB_PATH):
    """Open the database and return its connection."""
    path.parent.mkdir(exist_ok=True)
    return sqlite3.connect(path)