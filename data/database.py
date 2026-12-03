"""Connect to the Duckdb database."""

from pathlib import Path

import duckdb

DB_PATH = Path("data/radio.db")

def get_connection() -> duckdb.DuckDBPyConnection:
    """Return database connection."""

    return duckdb.connect(str(DB_PATH))


def initialise_database() -> None:
    """Create required database tables."""

    with get_connection() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS stations (
                station_uuid TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                country_code TEXT,
                category TEXT,
                stream_url TEXT,
                homepage TEXT,
                favicon TEXT,
                votes INTEGER,
            last_checked TIMESTAMP
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS favourites (
                station_uuid TEXT PRIMARY KEY,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)