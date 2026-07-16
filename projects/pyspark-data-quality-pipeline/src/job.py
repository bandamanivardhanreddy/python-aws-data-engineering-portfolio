import argparse
from pathlib import Path

from pyspark.sql import SparkSession

from src.transforms import (
    add_validation_results,
    aggregate_metrics,
    rejected_records,
    standardize_orders,
    valid_records,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="PySpark data-quality portfolio pipeline")
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    output = Path(args.output)

    spark = (
        SparkSession.builder
        .appName("portfolio-data-quality-pipeline")
        .master("local[*]")
        .getOrCreate()
    )

    raw_df = spark.read.json(args.input)
    checked_df = add_validation_results(standardize_orders(raw_df))

    valid_df = valid_records(checked_df)
    rejected_df = rejected_records(checked_df)
    metrics_df = aggregate_metrics(valid_df)

    valid_df.write.mode("overwrite").parquet(str(output / "curated_orders"))
    rejected_df.write.mode("overwrite").json(str(output / "rejected_orders"))
    metrics_df.write.mode("overwrite").parquet(str(output / "order_metrics"))

    spark.stop()


if __name__ == "__main__":
    main()
