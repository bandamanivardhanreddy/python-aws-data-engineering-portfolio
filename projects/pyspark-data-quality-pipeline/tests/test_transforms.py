from decimal import Decimal

import pytest
from pyspark.sql import SparkSession

from src.transforms import (
    add_validation_results,
    aggregate_metrics,
    rejected_records,
    standardize_orders,
    valid_records,
)


@pytest.fixture(scope="session")
def spark():
    session = (
        SparkSession.builder
        .master("local[1]")
        .appName("portfolio-tests")
        .getOrCreate()
    )
    yield session
    session.stop()


def test_validation_and_aggregation(spark):
    data = [
        ("O-1", " ALICE@EXAMPLE.COM ", "100.00", "created", "2026-07-01"),
        ("O-2", "", "50.00", "created", "2026-07-02"),
        ("O-3", "bob@example.com", "bad", "completed", "2026-07-03"),
    ]
    columns = ["order_id", "customer_email", "amount", "status", "order_date"]

    df = spark.createDataFrame(data, columns)
    checked = add_validation_results(standardize_orders(df))

    valid = valid_records(checked)
    rejected = rejected_records(checked)

    assert valid.count() == 1
    assert rejected.count() == 2

    row = valid.first()
    assert row.customer_email == "alice@example.com"
    assert row.status == "CREATED"
    assert row.amount == Decimal("100.00")

    metrics = aggregate_metrics(valid).first()
    assert metrics.order_count == 1
    assert metrics.total_amount == Decimal("100.00")
