# Weather Data Pipeline (practice project)
Oracle + REST API -> Kafka / Fivetran -> S3 or ADLS -> Databricks -> Snowflake + dbt -> Power BI.
Airflow runs it, GitHub Actions ships it.

Order: oracle/setup.sql, kafka/, fivetran/, databricks/, dbt/, airflow/.
Setup: `pip install -r requirements.txt` (install fivetran-connector-sdk in a separate environment).
Replace every <placeholder>. Copy .env.example to .env. Never commit keys or passwords.
Passwords here are for local practice only.
