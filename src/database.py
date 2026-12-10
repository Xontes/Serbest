"""PostgreSQL helpers for loading and querying processed sales."""

import os
from pathlib import Path

import pandas as pd
import psycopg
from psycopg.rows import dict_row

ROOT = Path(__file__).resolve().parents[1]


def initialize_database(database_url: str | None = None) -> None:
    """Create the sales table using the project's schema file."""
    url = database_url or os.environ["DATABASE_URL"]
    schema = (ROOT / "sql" / "schema.sql").read_text(encoding="utf-8")
    with psycopg.connect(url) as connection:
        connection.execute(schema)


def load_sales(data: pd.DataFrame, database_url: str | None = None) -> int:
    """Insert records into PostgreSQL and return the inserted row count."""
    url = database_url or os.environ["DATABASE_URL"]
    rows = [
        (
            int(row.record_id),
            row.sale_date.date(),
            row.region,
            row.product,
            int(row.quantity),
            float(row.unit_price),
            float(row.revenue),
        )
        for row in data.itertuples(index=False)
    ]
    with psycopg.connect(url) as connection:
        with connection.cursor() as cursor:
            cursor.executemany(
                """
                INSERT INTO sales
                    (record_id, sale_date, region, product, quantity, unit_price, revenue)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (record_id) DO UPDATE SET
                    sale_date = EXCLUDED.sale_date,
                    region = EXCLUDED.region,
                    product = EXCLUDED.product,
                    quantity = EXCLUDED.quantity,
                    unit_price = EXCLUDED.unit_price,
                    revenue = EXCLUDED.revenue
                """,
                rows,
            )
    return len(rows)


def get_region_totals(database_url: str | None = None) -> list[dict]:
    """Return revenue totals by region from the PostgreSQL database."""
    url = database_url or os.environ["DATABASE_URL"]
    query = (ROOT / "sql" / "queries.sql").read_text(encoding="utf-8")
    with psycopg.connect(url, row_factory=dict_row) as connection:
        return connection.execute(query).fetchall()
