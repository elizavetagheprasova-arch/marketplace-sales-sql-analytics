# Senior Data Analytics | Elizaveta Cheprasova

**Business analytics portfolio · Profitability, demand forecasting, retention, inventory and data engineering**

[Live portfolio](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/projects/) · [Interactive forecasts](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/projects/ml-forecast/) · [CV](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/resume-en/)

## Problem
Growth in turnover or conversion does not necessarily translate into profit. The business needs to identify margin leakage, improve inventory capital productivity and produce reliable KPIs quickly.

## Data
Reproducible project dataset: 150,000 order rows, 6,500 customer IDs, 5,000 SKUs, 240,000 monthly inventory records and 4,000 experiment participants. Data generated deterministically for the project; no historical employer records are published. [Generator](python/build_data.py).

## Approach
SQL aggregation, cohorts and RFM, contribution-based unit economics, statistical experiments, rolling forecast validation, dimensional modelling, Airflow and pre-analysis integrity checks. [SQL](sql/) · [Python](python/) · [Airflow](airflow/).

## Results

| Project result | Decision |
|---|---|
| Forecast WAPE 2.44% vs 13.87% | Pilot forecast-led replenishment |
| Conversion +7.65 pp; contribution −RUB 22.48/client | Evaluate discounts by contribution |
| SQL query 20.33× faster; financial totals unchanged | Optimize selective reporting with measured query plans |
| Data integrity 11/11; injected errors 5/5 detected | Block unreliable data before reporting |

![Key project insights](bi/impact-preview.svg)

## Business Value

- **Working capital:** use forecast-driven replenishment and GMROI to identify slow-moving stock and prioritize purchasing.
- **Profit protection:** evaluate price changes by contribution, not conversion alone. In the pricing scenario, a rollout to 10,000 participants at the observed difference implies approximately RUB 224,800 less contribution, assuming the same effect.
- **Operating efficiency:** reporting time fell from 8 hours to 15 minutes in reported branch experience; the separate SQL benchmark reduced median query latency by 95.08%.
- **Potential financial impact:** inventory savings = reduction in average inventory × annual carrying-cost rate; procurement savings = unit-cost reduction × purchased quantity. Actual ROI requires measured savings and implementation costs.

## Key Insights

| Finding | Management decision |
|---|---|
| Conversion 33.95% → 41.60%, contribution −RUB 22.48 per assigned client | Do not scale the discount on conversion alone. |
| Ridge WAPE 2.44% versus seasonal naive 13.87% | Pilot forecast-driven replenishment and monitor stockouts and realized margin. |
| Revenue decomposition: frequency +RUB 34.28M in the project calculation | Test repeat-purchase initiatives before allocating acquisition spend. |
| 20.33× faster selective SQL query; financial totals unchanged | Use measured query plans and reconciliation before scaling reporting. |

## Data Architecture

```mermaid
flowchart LR
  A[Source tables / CSV] --> B[Python ingestion]
  B --> C[SQLite staging]
  C --> D[Quality gate]
  D --> E[SQL facts and dimensions]
  E --> F[KPI marts and forecasts]
  F --> G[HTML dashboards / CSV / BI specifications]
  D --> H[Investigate exceptions]
```

The reproducible implementation uses [data generation](python/build_data.py), [quality checks](python/sql_quality_benchmark.py), [SQL transformations](sql/), [dimensional modelling](python/extend_analytics.py), [forecasting](python/ml_forecast.py) and [Airflow orchestration](airflow/). The 1C/CRM/Excel reconciliation is professional work context; this pipeline is the separate portfolio implementation. The quality gate runs independently; the existing Airflow DAG has its own output verification. Power BI measures are specifications rather than a deployed native report.

## Executive Summary — decisions first

The pricing experiment shows that conversion growth can destroy contribution margin: a larger discount lifted conversion from 33.95% to 41.60% but reduced contribution by RUB 22.48 per assigned client. Prioritize contribution margin and inventory capital productivity rather than conversion or revenue alone. In the forecast project, Ridge Regression delivered 2.44% WAPE versus 13.87% for seasonal naive in a 12-month rolling one-step evaluation. Use this evidence to pilot forecast-driven replenishment, monitor stock availability and measure realized margin before scaling; model results are scenario calculations, separate from historical employer outcomes.

**Business impact through data: profitability, customer retention, inventory productivity and reporting efficiency.**

[Live dashboards](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/projects/#dashboards) · [GMROI calculator](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/projects/gmroi/) · [CV RU](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/resume/) · [CV EN](https://shy-smoke-a5ad.elizavetagheprasova.workers.dev/resume-en/) · [Telegram](https://t.me/ElizavetaCheprasova)

## Executive summary — 30 seconds

I combine four years of wholesale management and commercial analytics with reproducible data products. My work addresses three executive questions: **where profit is lost, where working capital is tied up, and which actions improve performance.**

| Business outcome | Result from reported branch experience | Method |
|---|---:|---|
| Reporting cycle | 8 h → 15 min (−96.9%; 32× faster) | KPI standardization, 1C/CRM/Excel reconciliation |
| Purchase price, one SKU | RUB 365 → 210 (−42.47%; RUB 155/unit) | Supplier comparison and negotiation |
| Procurement quotations | ~10% reduction over two months | Sourcing analysis |
| Management indicators | ~40 → 10 key KPIs | Common calculation rules |

These are reported work outcomes, not an independently audited financial statement. Aggregate cash savings and financial ROI require actual volume and investment-cost records.

![Product funnel conversion and revenue drivers](bi/growth-drivers.svg)

## Professional project experience — decisions and measurable analytical outputs

The following are reproducible project calculations, distinct from historical employer outcomes.

| Decision | Analytical solution | Calculated result / implication |
|---|---|---|
| Which customers need retention actions? | [Cohort analysis](sql/01_retention.sql), RFM | M1 retention 32.34%; segment follow-up by repeat-purchase behavior |
| Is customer acquisition economically viable? | [Unit economics](sql/02_unit_economics.sql) | CAC RUB 2,438.73; observed contribution/CAC 18.0; median payback 3 months among recovered customers |
| Should the larger discount roll out? | [Experiment analysis](sql/03_experiment.sql) | Conversion 33.95% → 41.60%, but contribution −RUB 22.48/client; avoid scaling based on conversion alone |
| What drives revenue change? | [Revenue decomposition](sql/04_revenue.sql) | RUB 218.20M → 258.96M; frequency +34.28M, AOV +6.05M, customer base +0.44M |
| Can demand planning be improved? | [Forecasting](sql/05_forecast.sql) | Holt–Winters WAPE 4.22% on a 12-month holdout; error metric, not a production accuracy guarantee |
| Is inventory capital productive? | [Inventory analytics](sql/06_inventory.sql), [GMROI dashboard](gmroi/index.html) | GMROI 1.8837, turnover 2.9337×, DIO 124.42 days; separate GMROI calculation scenario 2.00 → 2.30 (+15%) |
| Can decision data be trusted? | [Data quality](sql/07_data_quality.sql), Airflow, metric dictionary | Reconciliation and integrity checks across 150,000 generated order rows, 240,000 inventory records |

**Decision principle:** optimize contribution and capital productivity, not vanity metrics. GMROI is gross profit relative to average inventory cost, not financial ROI. No unsupported realized ROI is claimed.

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

**20.33× faster; 95.08% lower latency** in the recorded benchmark on 150,000 generated order rows (SQLite 3.46.1). Result equivalence: PASS. A selective month query benefits from the index; broader ranges may prefer a scan. Write and storage overhead were not measured. This is a project benchmark, not an employer production SLA.

**Data integrity:** 11 blocking checks passed with zero failures (duplicate IDs, required NULLs, orphan keys, invalid ranges, month format, revenue, COGS and contribution reconciliation). All five intentionally injected error categories were detected. IQR flagged 2,342 high-revenue rows for review; no automatic deletion. Invalid data blocks reporting; statistical outliers require investigation.

[Benchmark source](python/sql_quality_benchmark.py) · [Revenue query](sql/04_revenue.sql) · [Core integrity SQL](sql/07_data_quality.sql) · [Verified CI run](https://github.com/elizavetagheprasova-arch/marketplace-sales-sql-analytics/actions/runs/48226971997)

Run after generating the portfolio dataset: `python python/sql_quality_benchmark.py --db data/analytics.sqlite`.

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
- [Airflow DAG](airflow/dags/portfolio_etl.py) — manual synthetic ETL orchestration with retries and quality gates. Integration run passed: [GitHub Actions](https://github.com/elizavetagheprasova-arch/marketplace-sales-sql-analytics/actions/runs/48069509702).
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

Reproduce from the senior-data-analytics directory: `python python/ml_forecast.py --self-test --orders data/orders.csv --out bi/ml_forecast` after running the data generator.

