"""Generate the committed sample dataset and print a brief quality report."""

from src.sales_pipeline import (
    analyze_sales,
    check_quality,
    collect_sales,
    process_sales,
    save_dataset,
)


def main() -> None:
    processed = process_sales(collect_sales())
    save_dataset(processed, "data/sales.csv")
    print(f"Quality: {check_quality(processed)}")
    print(f"Statistics: {analyze_sales(processed)}")


if __name__ == "__main__":
    main()
