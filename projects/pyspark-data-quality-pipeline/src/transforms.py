from pyspark.sql import DataFrame
from pyspark.sql import functions as F


def standardize_orders(df: DataFrame) -> DataFrame:
    return (
        df.withColumn("customer_email", F.lower(F.trim(F.col("customer_email"))))
        .withColumn("status", F.upper(F.trim(F.col("status"))))
        .withColumn("amount", F.col("amount").cast("decimal(12,2)"))
        .withColumn("order_date", F.to_date("order_date", "yyyy-MM-dd"))
    )


def add_validation_results(df: DataFrame) -> DataFrame:
    rejection_reason = (
        F.when(F.col("order_id").isNull() | (F.trim(F.col("order_id")) == ""), "missing_order_id")
        .when(
            F.col("customer_email").isNull() | (F.trim(F.col("customer_email")) == ""),
            "missing_customer_email",
        )
        .when(F.col("amount").isNull(), "invalid_amount")
        .when(F.col("amount") <= 0, "non_positive_amount")
        .when(F.col("order_date").isNull(), "invalid_order_date")
    )
    return df.withColumn("rejection_reason", rejection_reason)


def valid_records(df: DataFrame) -> DataFrame:
    return df.filter(F.col("rejection_reason").isNull()).drop("rejection_reason")


def rejected_records(df: DataFrame) -> DataFrame:
    return df.filter(F.col("rejection_reason").isNotNull())


def aggregate_metrics(df: DataFrame) -> DataFrame:
    return (
        df.groupBy("status")
        .agg(
            F.count("*").alias("order_count"),
            F.sum("amount").alias("total_amount"),
            F.avg("amount").alias("average_amount"),
        )
        .orderBy("status")
    )
