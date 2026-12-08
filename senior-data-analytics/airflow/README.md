# Apache Airflow — portfolio ETL

Synthetic demonstration only. The DAG orchestrates three tasks: generate and load data, run analytics with quality checks, verify the seven case outputs. Retries and single active run limit overlap. The DAG is manual-triggered to avoid infrastructure costs.

Use a separate local environment with Apache Airflow 2.10 or 2.11 installed with its official Python-version constraints. Install ../requirements.txt as well. Set PORTFOLIO_ROOT to the absolute senior-data-analytics directory and AIRFLOW__CORE__DAGS_FOLDER to its airflow/dags directory.

Run:
```bash
airflow dags list-import-errors
airflow dags test portfolio_synthetic_etl 2026-01-01
```
No external data sources or credentials are required. The pipeline replaces local demonstration datasets; never point it at production data. An Airflow runtime execution needs separate verification; compilation alone is not proof of scheduler execution.
