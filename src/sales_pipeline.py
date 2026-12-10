"""Create, process, and validate the project's sales dataset."""

from pathlib import Path

import numpy as np
import pandas as pd

COLUMNS = ["record_id", "sale_date", "region", "product", "quantity", "unit_price"]
REGIONS = ["Baku", "Ganja", "Sumqayit", "Lankaran"]
PRODUCTS = ["Laptop", "Phone", "Tablet", "Monitor", "Keyboard"]


def collect_sales(records: int = 5_000, seed: int = 42) -> pd.DataFrame:
    """Generate reproducible synthetic sales records as a local data source."""
    if records < 1:
        raise ValueError("records must be at least 1")

    rng = np.random.default_rng(seed)
    dates = pd.Timestamp("2025-01-01") + pd.to_timedelta(
        rng.integers(0, 365, size=records), unit="D"
    )
    return pd.DataFrame(
        {
            "record_id": np.arange(1, records + 1),
            "sale_date": dates,
            "region": rng.choice(REGIONS, size=records),
            "product": rng.choice(PRODUCTS, size=records),
            "quantity": rng.integers(1, 21, size=records),
            "unit_price": np.round(rng.uniform(5, 2_000, size=records), 2),
        },
        columns=COLUMNS,
    )


def process_sales(data: pd.DataFrame) -> pd.DataFrame:
    """Return a cleaned copy and calculate the revenue for each sale."""
    missing_columns = set(COLUMNS) - set(data.columns)
    if missing_columns:
        raise ValueError(f"Missing columns: {', '.join(sorted(missing_columns))}")

    result = data[COLUMNS].copy()
    result["sale_date"] = pd.to_datetime(result["sale_date"], errors="coerce")
    result["revenue"] = (result["quantity"] * result["unit_price"]).round(2)
    return result


def check_quality(data: pd.DataFrame) -> dict[str, int | bool]:
    """Summarize key dataset quality checks without modifying the input."""
    required = set(COLUMNS)
    missing_count = int(data[list(required)].isna().sum().sum())
    return {
        "row_count": len(data),
        "missing_values": missing_count,
        "duplicate_ids": int(data["record_id"].duplicated().sum()),
        "invalid_quantity": int((data["quantity"] <= 0).sum()),
        "valid": (
            len(data) >= 5_000
            and missing_count == 0
            and data["record_id"].is_unique
            and bool((data["quantity"] > 0).all())
        ),
    }


def analyze_sales(data: pd.DataFrame) -> dict[str, float | int]:
    """Calculate concise descriptive statistics using NumPy and Pandas."""
    revenue = data["revenue"].to_numpy(dtype=float)
    return {
        "records": int(len(data)),
        "total_revenue": round(float(np.sum(revenue)), 2),
        "average_revenue": round(float(np.mean(revenue)), 2),
        "median_revenue": round(float(np.median(revenue)), 2),
        "revenue_std_dev": round(float(np.std(revenue)), 2),
    }


def save_dataset(data: pd.DataFrame, path: str | Path) -> None:
    """Write processed records to CSV, creating the parent folder if needed."""
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    data.to_csv(destination, index=False)
