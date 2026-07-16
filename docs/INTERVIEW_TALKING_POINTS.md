# Interview Talking Points

## Project 1: Serverless Order API

**Problem:** Build a scalable API that supports transactional records and low-latency audit events.

**Design:**

- FastAPI provides clear validation and OpenAPI documentation.
- Mangum adapts the ASGI application for AWS Lambda.
- Aurora PostgreSQL stores normalized transactional data.
- DynamoDB stores audit events using an entity key and event timestamp.
- IAM should grant only required actions.
- CloudWatch would collect logs and operational metrics.

**Production Improvements:**

- Place Lambda and Aurora in the correct VPC configuration.
- Use RDS Proxy for controlled connection pooling.
- Store credentials in AWS Secrets Manager.
- Add API Gateway authorizers.
- Add idempotency keys for write endpoints.
- Add X-Ray tracing and alarms.

## Project 2: Liquibase Migrations

**Problem:** Prevent manual and inconsistent database changes.

**Design:**

- Each schema change is represented by a versioned changeset.
- Preconditions prevent invalid execution.
- Rollbacks provide a controlled recovery path.
- CI validates changes before deployment.
- Contexts separate seed or environment-specific operations.

**Production Improvements:**

- Use expand-and-contract migrations.
- Avoid destructive changes in the same release as application changes.
- Back up data before high-risk migrations.
- Require peer review for changesets.

## Project 3: PySpark Pipeline

**Problem:** Convert mixed-quality raw data into trusted analytics datasets.

**Design:**

- Standardization and validation are separate transformations.
- Rejected records retain a reason.
- Curated records are written as Parquet.
- Aggregations produce operational reporting metrics.
- Functions are independently testable.

## Questions You Should Be Ready to Answer

1. Why use Aurora instead of DynamoDB for orders?
2. How would you prevent Lambda from exhausting Aurora connections?
3. How do DynamoDB partition keys affect scalability?
4. How does Liquibase track executed changesets?
5. What happens when a Liquibase checksum changes?
6. How would you roll back a database release?
7. How would you test Lambda code without calling AWS?
8. How would you monitor API failures?
9. How would you handle duplicate API requests?
10. How do you retain bad records in an ETL pipeline?
