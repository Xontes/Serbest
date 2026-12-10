import os

import pandas as pd
import pytest

from src.database import get_region_totals, initialize_database, load_sales
from src.sales_pipeline import collect_sales, process_sales

pytestmark = pytest.mark.skipif(
    not os.getenv("DATABASE_URL"), reason="Set DATABASE_URL to run PostgreSQL integration tests"
)


def test_postgres_schema_load_and_region_query():
    data = process_sales(collect_sales())
    initialize_database()
    inserted = load_sales(data)
    totals = get_region_totals()

    assert inserted == 5_000
    assert sum(int(region["sale_count"]) for region in totals) == 5_000
    assert {region["region"] for region in totals} == set(data["region"])
