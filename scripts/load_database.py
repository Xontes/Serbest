"""Initialize PostgreSQL and load the generated CSV dataset."""

import pandas as pd

from src.database import initialize_database, load_sales
from src.sales_pipeline import process_sales


def main() -> None:
    data = process_sales(pd.read_csv("data/sales.csv"))
    initialize_database()
    print(f"Loaded {load_sales(data)} records.")


if __name__ == "__main__":
    main()
