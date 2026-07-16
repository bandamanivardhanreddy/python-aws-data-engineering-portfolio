# Python Cloud & Data Engineering Portfolio

A collection of employer-ready example projects demonstrating:

- Python REST API development
- AWS Lambda serverless architecture
- Amazon Aurora PostgreSQL-compatible database integration
- Amazon DynamoDB access patterns
- Liquibase database migrations
- Automated testing and CI/CD
- PySpark ETL pipelines
- Logging, validation, and production-minded design

## Projects

### 1. Serverless Order API
A Python FastAPI application designed to run locally or on AWS Lambda using Mangum.

Key features:

- REST endpoints for customers and orders
- Aurora/PostgreSQL-compatible persistence with SQLAlchemy
- DynamoDB event/audit storage
- Pydantic request validation
- Structured error handling
- Health endpoint
- Unit tests
- Docker support

Location: `projects/serverless-order-api`

### 2. Liquibase Aurora Migrations
Version-controlled database migrations designed for PostgreSQL and Amazon Aurora PostgreSQL.

Key features:

- Master changelog
- Table, index, constraint, and seed-data changesets
- Rollback support
- Preconditions
- Environment-aware properties
- Docker Compose example

Location: `projects/liquibase-aurora-migrations`

### 3. PySpark Data Quality Pipeline
A reusable PySpark ETL example that reads JSON data, validates records, standardizes fields, aggregates business metrics, and writes curated outputs.

Key features:

- Modular transformations
- Data-quality checks
- Reject handling
- Spark SQL/DataFrame API
- Unit-testable functions
- Sample input data

Location: `projects/pyspark-data-quality-pipeline`

## Suggested GitHub Repository Name

`python-aws-data-engineering-portfolio`

## How to Present This Repository

Use this repository to discuss:

1. Why Aurora was selected for transactional relational data.
2. Why DynamoDB was selected for low-latency event and audit access.
3. How Liquibase provides repeatable, version-controlled schema changes.
4. How Lambda changes connection-management and API design.
5. How testing and CI/CD reduce deployment risk.
6. How PySpark pipelines separate raw, rejected, and curated data.

## Quick Start

Each project has its own README with setup and execution instructions.

## Architecture Overview

```text
Client
  |
  v
FastAPI / AWS Lambda
  |               \
  v                v
Aurora/Postgres   DynamoDB
  |
  v
Liquibase schema migrations

Raw JSON/API/XML data
  |
  v
PySpark validation and transformation
  |
  +--> Curated data
  +--> Rejected records
```

## Disclaimer

This repository contains portfolio examples using synthetic data. It does not include proprietary client code, production credentials, or confidential information.
