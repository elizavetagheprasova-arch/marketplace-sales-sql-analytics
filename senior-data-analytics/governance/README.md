# Data Governance — единая методология метрик

[Metric dictionary](metrics_dictionary.csv): 17 business and statistical metrics, formulas, sources, grain, quality rules, refresh cadence and proposed ownership.

Business context: standardize reporting across 1C, CRM and spreadsheets. The case files reproduce the calculation workflow while keeping company figures confidential.

## Ownership and change control
- Business metric owner approves definitions and meaning.
- Analyst documents formula, data grain, lineage, refresh cadence and limitations.
- Pipeline owner implements validation and reproducibility.
- Changes require a versioned dictionary, downstream impact review and reconciliation before publication.

## Lineage
[Case archive](../case-inputs.zip) with clients, products, orders, inventory, expenses and experiments -> CSV -> SQLite -> SQL and Python -> BI datasets and charts -> dashboard.

Keep dimensions separate from facts. Aggregate each fact before combining. Monthly inventory snapshots are not additive over time. Distinguish observed contribution from forecast LTV, and experimental estimates from historical business achievements.

## Quality gates
Unique keys, valid references, required fields, revenue and margin reconciliation, expense reconciliation, inventory reconciliation, complete outputs. See python/analyze.py and sql/07_data_quality.sql.

[SQLite loader](../python/build_data.py) · [Data quality checks](../python/sql_quality_benchmark.py)
