import pandas as pd
import pytest

from src.sales_pipeline import (
    analyze_sales,
    check_quality,
    collect_sales,
    process_sales,
)


def test_collect_sales_generates_at_least_5000_reproducible_rows():
    first = collect_sales()
    second = collect_sales()

    assert len(first) == 5_000
    pd.testing.assert_frame_equal(first, second)


def test_collect_sales_rejects_empty_dataset():
    with pytest.raises(ValueError, match="at least 1"):
        collect_sales(0)


def test_process_sales_calculates_revenue_and_preserves_input():
    source = collect_sales(1)
    result = process_sales(source)

    assert "revenue" not in source.columns
    assert result.loc[0, "revenue"] == round(
        result.loc[0, "quantity"] * result.loc[0, "unit_price"], 2
    )


def test_quality_check_detects_duplicate_ids_and_invalid_quantity():
    data = process_sales(collect_sales(5_000))
    data.loc[1, "record_id"] = data.loc[0, "record_id"]
    data.loc[2, "quantity"] = 0

    result = check_quality(data)
    assert result["duplicate_ids"] == 1
    assert result["invalid_quantity"] == 1
    assert result["valid"] is False


def test_quality_check_detects_missing_values():
    data = process_sales(collect_sales(5_000))
    data.loc[0, "region"] = None

    assert check_quality(data)["missing_values"] == 1


def test_statistics_match_expected_values():
    data = process_sales(collect_sales())
    summary = analyze_sales(data)

    assert summary["records"] == 5_000
    assert summary["total_revenue"] == round(data["revenue"].sum(), 2)
    assert summary["median_revenue"] > 0
