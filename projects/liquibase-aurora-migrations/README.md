# Liquibase Aurora Migrations

A database migration project for PostgreSQL and Amazon Aurora PostgreSQL-compatible databases.

## Demonstrated Skills

- Version-controlled schema changes
- Liquibase master changelog
- Tables, indexes, constraints, and seed data
- Preconditions
- Rollback support
- Deployment validation
- CI/CD-friendly execution

## Run Locally

```bash
docker compose up -d
liquibase --defaults-file=liquibase.properties update
```

## Useful Commands

```bash
liquibase validate
liquibase status
liquibase update
liquibase rollback-count 1
liquibase history
```

For AWS usage, replace the local JDBC URL with the Aurora cluster endpoint and store credentials securely in the deployment platform.
