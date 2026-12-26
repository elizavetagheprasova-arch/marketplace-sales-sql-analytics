# Apache Airflow — portfolio ETL

The DAG orchestrates three tasks: verify and load the six CSV files from the case archive, run analytics with quality checks, verify the seven case outputs. Retries and single active run limit overlap. The DAG is manual-triggered to avoid infrastructure costs.

Use a separate local environment with Apache Airflow 2.10 or 2.11 installed with its official Python-version constraints. Install ../requirements.txt as well. Set PORTFOLIO_ROOT to the absolute senior-data-analytics directory and AIRFLOW__CORE__DAGS_FOLDER to its airflow/dags directory.

Run:
```bash
airflow dags list-import-errors
airflow dags test portfolio_csv_etl 2026-01-01
```
No external data sources or credentials are required. Use a separate checkout for the [case archive](../case-inputs.zip). The loader checks its SHA-256 digest and writes the local SQLite database.
