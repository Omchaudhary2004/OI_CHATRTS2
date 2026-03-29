import sqlite3
import json
from datetime import datetime
from pathlib import Path

# Database file lives at the project root
DB_PATH = Path(__file__).resolve().parent.parent / "market_data.db"


def _get_connection() -> sqlite3.Connection:
    """Return a connection with WAL mode for safer concurrent writes."""
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA journal_mode=WAL")
    return conn


def _init_db(conn: sqlite3.Connection) -> None:
    """Create the table if it doesn't exist yet."""
    conn.execute("""
        CREATE TABLE IF NOT EXISTS market_snapshots (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp   TEXT    NOT NULL,
            key         TEXT    NOT NULL,
            data        TEXT    NOT NULL
        )
    """)
    conn.execute("""
        CREATE INDEX IF NOT EXISTS idx_timestamp ON market_snapshots (timestamp)
    """)
    conn.commit()


def save_to_db(data: dict) -> None:
    """
    Save a market data snapshot to SQLite.

    Parameters
    ----------
    data : dict
        The dict returned by fetch_all().
        Each key (e.g. 'futures', 'nifty_currrent') becomes its own row.
        Values can be raw JSON strings or Python dicts/lists.

    Example
    -------
    >>> data = fetch_all(nifty, banknifty, nifty_expiry_dates, banknifty_expiry_dates[0])
    >>> save_to_db(data)
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    rows = []
    for key, value in data.items():
        # Accept both raw JSON strings and Python objects
        if isinstance(value, str):
            json_value = value          # already a JSON string from the API
        else:
            json_value = json.dumps(value)
        rows.append((timestamp, key, json_value))

    with _get_connection() as conn:
        _init_db(conn)
        conn.executemany(
            "INSERT INTO market_snapshots (timestamp, key, data) VALUES (?, ?, ?)",
            rows
        )
        conn.commit()

    print(f"[DB] Saved {len(rows)} record(s) at {timestamp} -> {DB_PATH.name}")
