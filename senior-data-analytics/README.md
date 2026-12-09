# Senior Data Analytics | Elizaveta Cheprasova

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

![Business impact charts: reporting time, pricing experiment, forecasting WAPE and GMROI](bi/impact-preview.svg)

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

