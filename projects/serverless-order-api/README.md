# Serverless Order API

A portfolio-grade Python API showing how FastAPI can be deployed to AWS Lambda and integrated with Aurora PostgreSQL and DynamoDB.

## Features

- FastAPI REST API
- AWS Lambda adapter using Mangum
- SQLAlchemy persistence
- PostgreSQL/Aurora-compatible schema
- DynamoDB audit event writes
- Pydantic validation
- Dependency injection
- Unit tests
- Docker support

## Endpoints

- `GET /health`
- `POST /customers`
- `GET /customers/{customer_id}`
- `POST /orders`
- `GET /orders/{order_id}`

## Local Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env
docker compose up -d
uvicorn app.main:app --reload
```

Open API documentation at:

```text
http://localhost:8000/docs
```

## Run Tests

```bash
pytest -q
```

## AWS Notes

- Package the application for Lambda.
- Configure `DATABASE_URL` for Aurora PostgreSQL.
- Configure `AUDIT_TABLE_NAME` for DynamoDB.
- Attach least-privilege IAM permissions.
- For production Lambda-to-Aurora connectivity, use RDS Proxy or another controlled connection-management strategy.
