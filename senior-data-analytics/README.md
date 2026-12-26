# Elizaveta Cheprasova | Data Analyst · Business & Operations Analytics

[Live portfolio](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/projects/) · [Interactive forecasts](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/projects/ml-forecast/) · [CV](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/resume-en/)

## Analytics projects

These cases come from my work. I recreated the data to keep company figures confidential.

I use sales, customer and stock data to decide when to reorder, how to evaluate a discount and which figures to check before sharing a report.

| Decision | Analytical solution | Calculated result / implication |
|---|---|---|
| Which customers need retention actions? | [Cohort analysis](sql/01_retention.sql), RFM | M1 retention 32.34%; segment follow-up by repeat-purchase behavior |
| Is customer acquisition economically viable? | [Unit economics](sql/02_unit_economics.sql) | CAC RUB 2,438.73; observed contribution/CAC 18.0; median payback 3 months among recovered customers |
| Should the larger discount roll out? | [Experiment analysis](sql/03_experiment.sql) | Conversion 33.95% → 41.60%, but contribution −RUB 22.48/client; avoid scaling based on conversion alone |
| What drives revenue change? | [Revenue decomposition](sql/04_revenue.sql) | RUB 218.20M → 258.96M; frequency +34.28M, AOV +6.05M, customer base +0.44M |
| Can demand planning be improved? | [Forecasting](sql/05_forecast.sql) | Holt–Winters WAPE 4.22% on a 12-month holdout |
| Is inventory capital productive? | [Inventory analytics](sql/06_inventory.sql), [GMROI dashboard](gmroi/index.html) | GMROI 1.8837, turnover 2.9337×, DIO 124.42 days; separate GMROI calculation scenario 2.00 → 2.30 (+15%) |
| Can decision data be trusted? | [Data quality](sql/07_data_quality.sql), Airflow, metric dictionary | Reconciliation and integrity checks across 150,000 order rows, 240,000 inventory records |

[Download the six CSV files](case-inputs.zip) · [SQLite loader](python/build_data.py) · [Run the analysis](#run)

GMROI measures gross profit per unit of average inventory cost.

[Complete RU/EN portfolio](index.html)

## SQL Performance & Data Integrity

**Business problem:** fast monthly reporting without compromising financial accuracy. Designed an isolated SQLite benchmark with a half-open date range and a covering index; no unnecessary dimension joins. Compared EXPLAIN QUERY PLAN and equivalent financial results.

| Measured outcome | Before | After |
|---|---:|---:|
| Median latency, 9 warm runs | 6.348918 ms | 0.312321 ms |
| Access path | SCAN | SEARCH USING COVERING INDEX |
| Order count | 3,838 | 3,838 |
| Revenue, RUB | 21,760,754.58 | 21,760,754.58 |
| Contribution, RUB | 8,322,641.58 | 8,322,641.58 |

**20.33× faster; 95.08% lower latency** in the recorded benchmark on 150,000 order rows (SQLite 3.46.1). Result equivalence: PASS. A selective month query benefits from the index; broader ranges may prefer a scan. Write and storage overhead were not measured.

**Data integrity:** 11 blocking checks passed with zero failures (duplicate IDs, required NULLs, orphan keys, invalid ranges, month format, revenue, COGS and contribution reconciliation). All five intentionally injected error categories were detected. IQR flagged 2,342 high-revenue rows for review; no automatic deletion. Invalid data blocks reporting; statistical outliers require investigation.

[Benchmark source](python/sql_quality_benchmark.py) · [Revenue query](sql/04_revenue.sql) · [Core integrity SQL](sql/07_data_quality.sql) · [Verified CI run](https://github.com/elizavetagheprasova-arch/marketplace-sales-sql-analytics/actions/runs/48226971997)

Run after loading the portfolio dataset: `python python/sql_quality_benchmark.py --db data/analytics.sqlite`.

## Run
From this directory:
```bash
python -m pip install -r requirements.txt
python python/build_data.py
python python/analyze.py
```
SQL queries use SQLite. The archive contains 6,500 clients, 5,000 products, 150,000 single-SKU orders, 240,000 monthly stock records and a separate randomized 4,000-client pricing experiment. The loader verifies the archive checksum before importing the CSV files into SQLite.

## Boundaries
First observed order is not necessarily acquisition. Observed contribution/CAC is not predictive LTV. Stockout days and purchase histories were recreated independently, so the analysis cannot establish a causal effect on churn. The forecast predicts observed sales, not unconstrained demand. Projected losses are scenario estimates. See the Power BI measure definitions for the formulas.

## Data Engineering & Data Governance
- [Airflow DAG](airflow/dags/portfolio_etl.py) — manual ETL orchestration with retries and quality gates. Integration run passed: [GitHub Actions](https://github.com/elizavetagheprasova-arch/marketplace-sales-sql-analytics/actions/runs/48069509702).
- [Airflow setup](airflow/README.md).
- [Business metrics dictionary](governance/metrics_dictionary.csv) — 17 governed metrics.
- [Governance methodology and lineage](governance/README.md).

## Professional project experience — interactive dashboards
- [GMROI & Profit Optimization](gmroi/index.html) — period comparison, profit/inventory factor bridge, CSV export and print.
- [Complete dashboard portfolio](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/projects/#dashboards).
- [Russian resume](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/resume/) · [English resume](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/resume-en/).

## Advanced analytics: RFM, Snowflake Schema, SciPy and GMROI

- [Implementation](python/extend_analytics.py) · [Automated verification](python/test_extension.py).
- Run `python python/test_extension.py` from this directory; then `python python/extend_analytics.py --data data --out bi/advanced` after loading the portfolio data.
- Outputs: customer RFM scores, normalized dimensional SQLite database, reconciled sales totals, GMROI comparison over two complete 12-month periods and Welch's test with MDE.
- The 15% GMROI test verifies the formula on a controlled fixture.

## ML Demand Forecasting — statistical modelling

**Decision:** choose a forecasting method for replenishment that improves on simple baselines without future-data leakage.

![Rolling forecast chart](bi/ml_forecast/forecast.svg)

| Model | Holdout WAPE | MAE (units) |
|---|---:|---:|
| Seasonal naive | 13.87% | 2,452.75 |
| Moving average (3) | 11.77% | 2,082.33 |
| Ridge Regression | **2.44%** | **431.84** |

Relative error reduction vs seasonal naive: 82.4%. Validation selected ridge and alpha before the final test period; each prediction uses past observations only. This is a rolling one-month-ahead forecast of observed sales, not a 12-month fixed-origin forecast or unconstrained demand.

[Interactive project dashboard](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/projects/ml-forecast/) · [Python implementation](python/ml_forecast.py) · [Metrics](bi/ml_forecast/metrics.json) · [Predictions CSV](bi/ml_forecast/predictions.csv)

Reproduce from the senior-data-analytics directory: `python python/ml_forecast.py --self-test --orders data/orders.csv --out bi/ml_forecast` after loading the CSV files.

