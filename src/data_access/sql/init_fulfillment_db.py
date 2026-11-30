"""SQLite bootstrapper for SaigonBite Fulfillment tables (author: 524H0023)."""
from __future__ import annotations

from pathlib import Path
import sqlite3


class FulfillmentDatabaseInitializer:
    """Applies fulfillment_schema.sql to a local SQLite database file."""

    def __init__(self, db_path: Path, schema_path: Path):
        self.db_path = db_path
        self.schema_path = schema_path

    def initialize(self) -> list[str]:
        schema_sql = self.schema_path.read_text(encoding="utf-8")
        with sqlite3.connect(self.db_path) as conn:
            conn.executescript(schema_sql)
            rows = conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
            ).fetchall()
        return [row[0] for row in rows]


if __name__ == "__main__":
    base = Path(__file__).resolve().parent
    initializer = FulfillmentDatabaseInitializer(
        db_path=base / "saigonbite_fulfillment.db",
        schema_path=base / "fulfillment_schema.sql",
    )
    tables = initializer.initialize()
    print(f"Initialized SQLite DB with tables: {', '.join(tables)}")
