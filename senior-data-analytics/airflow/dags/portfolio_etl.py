"""Synthetic portfolio orchestration; requires Apache Airflow 2.10 or 2.11."""
from datetime import datetime, timedelta, timezone
from pathlib import Path
import json
import os
import subprocess
import sys
from airflow import DAG
from airflow.operators.python import PythonOperator

ROOT = Path(os.environ.get("PORTFOLIO_ROOT", Path(__file__).resolve().parents[2]))

def run_script(name):
    subprocess.run([sys.executable, str(ROOT / "python" / name)], cwd=ROOT, check=True)

def validate_outputs():
    result = json.loads((ROOT / "bi" / "results.json").read_text())
    if not {f"{i:02}" for i in range(1, 8)}.issubset(result):
        raise ValueError("Incomplete analytics outputs")
    if result["07"]["orders"] != 150000 or result["07"]["clients"] != 6500:
        raise ValueError("Unexpected synthetic data volume")
    if not result["07"]["checks"].startswith("PASS"):
        raise ValueError("Data quality checks failed")

with DAG(
    dag_id="portfolio_synthetic_etl",
    start_date=datetime(2026, 1, 1, tzinfo=timezone.utc),
    schedule=None,
    catchup=False,
    max_active_runs=1,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=2)},
    tags=["portfolio", "synthetic", "etl"],
) as dag:
    generate = PythonOperator(task_id="extract_transform_load", python_callable=run_script, op_kwargs={"name": "build_data.py"})
    analyze = PythonOperator(task_id="analytics_and_quality", python_callable=run_script, op_kwargs={"name": "analyze.py"})
    verify = PythonOperator(task_id="verify_outputs", python_callable=validate_outputs)
    generate >> analyze >> verify
