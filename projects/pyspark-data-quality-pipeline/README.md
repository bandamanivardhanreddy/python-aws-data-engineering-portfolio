# PySpark Data Quality Pipeline

A compact ETL portfolio project that converts raw JSON order data into curated and rejected datasets.

## Pipeline Steps

1. Read raw JSON records.
2. Standardize email and status fields.
3. Cast amount and date fields.
4. Validate required attributes.
5. Separate valid and rejected records.
6. Aggregate valid order metrics.
7. Write Parquet outputs.

## Run

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
python src/job.py \
  --input data/sample_orders.json \
  --output output
```

## Test

```bash
pytest -q
```

## Employer Discussion Points

- DataFrame transformations are separated into reusable functions.
- Invalid records are retained with rejection reasons rather than silently dropped.
- Schema normalization is explicit.
- Curated outputs use Parquet for efficient downstream analytics.
