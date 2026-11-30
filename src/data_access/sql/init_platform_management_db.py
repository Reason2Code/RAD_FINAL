"""SQLite bootstrapper for UC #14 & UC #16 Platform Management tables (author: 524H0006)."""
from __future__ import annotations

from contextlib import closing
from pathlib import Path
import sqlite3


class PlatformManagementDatabaseInitializer:
    """Applies platform_management_schema.sql (standalone or unified with other subsystems) to SQLite."""

    def __init__(self, db_path: Path, schema_paths: list[Path]):
        self.db_path = db_path
        self.schema_paths = schema_paths

    def initialize(self) -> list[str]:
        with closing(sqlite3.connect(self.db_path)) as conn:
            conn.execute("PRAGMA foreign_keys = ON;")
            for schema_path in self.schema_paths:
                conn.executescript(schema_path.read_text(encoding="utf-8"))
            rows = conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
            ).fetchall()
        return [row[0] for row in rows]


if __name__ == "__main__":
    base = Path(__file__).resolve().parent
    initializer = PlatformManagementDatabaseInitializer(
        db_path=base / "saigonbite_all.db",
        schema_paths=[
            base / "fulfillment_schema.sql",
            base / "customer_order_schema.sql",
            base / "platform_management_schema.sql",
        ],
    )
    tables = initializer.initialize()
    print(f"Initialized unified SQLite DB with {len(tables)} tables: {', '.join(tables)}")
