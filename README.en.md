# Marketplace Sales and Operations Analytics

[Русская документация](README.md) · [Contributing](CONTRIBUTING.md) · [License scope](LICENSE-SCOPE.md)

A portfolio of SQL examples for analysts working with marketplace sales, inventory, and procurement. The SQLite examples give analysts a reproducible way to check how operational metrics behave in edge cases. They run in memory using synthetic fixtures, with no external database or account required.

## SQL examples

| File | What it covers |
| --- | --- |
| [SQLite operations queries](sql/operations_cases.sql) | First negative stock balance by SKU and warehouse, procurement reconciliation, and plan-versus-actual reporting. |
| [SQLite regression tests](tests/test_operations_cases.py) | Example schemas and fixtures, including same-time stock events, zero stock, multiple receipts and payments, signed balances, and incomplete plan-versus-actual data. |
| [PostgreSQL marketplace queries](sql/analysis_examples.sql) | Sales and estimated profit by product and month, category margins, ABC analysis by revenue, and data-quality checks. Use a demo schema matching the column list in the file. The SQLite test suite covers the operations queries. |

Inventory movements include opening balances, with IDs breaking ties between events at the same time. Procurement totals aggregate receipts and payments before joining them to orders. A negative received-minus-paid balance indicates a prepayment or overpayment. The plan-versus-actual query preserves keys that exist on either side and leaves percentage variance undefined when the plan is missing or zero.

## Run the regression tests

Clone the repository, then run this command from its root with Python 3.12:

```bash
python -m unittest discover -s tests -p test_operations_cases.py -v
```

The tests use Python's standard-library SQLite module. [GitHub Actions](.github/workflows/sql.yml) runs the suite on pushes and pull requests.

The [Russian README](README.md) describes the broader portfolio and its demos. The portfolio pages and CVs fall outside the SQL materials covered by the [license scope](LICENSE-SCOPE.md).
