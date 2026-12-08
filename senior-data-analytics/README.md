# Senior Data Analytics | Elizaveta Cheprasova

**Target role:** Senior Data Analyst | Business & Product Analytics | SQL, Python, Power BI | Unit Economics & Predictive Analytics.

[RU / EN portfolio and resume](index.html)

Seven reproducible cases informed by wholesale branch management experience (2022–2026). All datasets and calculated results are synthetic, not employer records. Historical results are self-reported and separate. Senior is a target role, not a historical job title.

## Run
From this directory:
```bash
python -m pip install -r requirements.txt
python python/build_data.py
python python/analyze.py
```
SQL queries use SQLite. The generator creates 6,500 clients, 5,000 products, 150,000 single-SKU orders, 240,000 monthly stock records and a separate randomized 4,000-client pricing experiment. Files are generated locally instead of committing large datasets.

## Boundaries
First observed order is not necessarily acquisition. Observed contribution/CAC is not predictive LTV. Stockouts are independently simulated; no causal claim about churn. The forecast predicts observed sales, not unconstrained demand. The experiment is synthetic; projected losses are scenario estimates. Power BI measures are specifications, not a native PBIX or a deployed corporate dashboard.

## Data Engineering & Data Governance
- [Airflow DAG](airflow/dags/portfolio_etl.py) — manual synthetic ETL orchestration with retries and quality gates. Airflow runtime verification pending.
- [Airflow setup](airflow/README.md).
- [Business metrics dictionary](governance/metrics_dictionary.csv) — 17 governed metrics.
- [Governance methodology and lineage](governance/README.md).

## Professional project experience — interactive dashboards
- [GMROI & Profit Optimization](gmroi/index.html) — period comparison, profit/inventory factor bridge, CSV export and print.
- [Complete dashboard portfolio](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/projects/#dashboards).
- [Russian resume](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/resume/) · [English resume](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/resume-en/).

## Advanced analytics: RFM, Snowflake Schema, SciPy and GMROI

- [Implementation](python/extend_analytics.py) · [Automated verification](python/test_extension.py).
- Run `python python/test_extension.py` from this directory; then `python python/extend_analytics.py --data data --out bi/advanced` after generating the portfolio data.
- Outputs: customer RFM scores, normalized dimensional SQLite database, reconciled sales totals, GMROI comparison over two complete 12-month periods and Welch's test with MDE.
- The 15% GMROI test verifies the formula on a controlled fixture, not a historical company result.
