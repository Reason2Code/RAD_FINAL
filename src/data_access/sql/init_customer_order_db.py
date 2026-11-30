"""SQLite bootstrapper for UC #1 & UC #3 tables (owner: 524H0003, integration: 524H0023)."""
from __future__ import annotations

from pathlib import Path
import sqlite3


class CustomerOrderDatabaseInitializer:
    """Applies customer_order_schema.sql (and optionally fulfillment_schema.sql) to SQLite."""

    def __init__(self, db_path: Path, schema_paths: list[Path]):
        self.db_path = db_path
        self.schema_paths = schema_paths

    def initialize(self) -> list[str]:
        with sqlite3.connect(self.db_path) as conn:
            for schema_path in self.schema_paths:
                conn.executescript(schema_path.read_text(encoding="utf-8"))
            rows = conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
            ).fetchall()
        return [row[0] for row in rows]


if __name__ == "__main__":
    base = Path(__file__).resolve().parent
    initializer = CustomerOrderDatabaseInitializer(
        db_path=base / "saigonbite_all.db",
        schema_paths=[
            base / "customer_order_schema.sql",
            base / "fulfillment_schema.sql",
            base / "platform_management_schema.sql",
        ],
    )
    tables = initializer.initialize()
    print(f"Initialized unified SQLite DB with {len(tables)} tables: {', '.join(tables)}")
