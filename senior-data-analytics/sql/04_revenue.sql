-- Grain: one order row. No dimensions are needed to calculate revenue, frequency or AOV.
-- Filter on the stored YYYY-MM month key before aggregation. Avoid SELECT * in the CTE.
-- For selective ranges, evaluate a month-leading index using EXPLAIN QUERY PLAN.
-- For broad annual ranges a full scan can be cheaper; do not force an index.
-- A covering index trades read speed for storage and insert/update cost.
-- Reproducible benchmark: ../python/sql_quality_benchmark.py
WITH years AS (
    SELECT CASE WHEN month < '2025-10' THEN 'prior' ELSE 'current' END AS period,
           client_id, revenue, contribution
    FROM orders
    WHERE month >= '2024-10' AND month < '2026-10'
)
SELECT period, COUNT(DISTINCT client_id) AS active_clients,
       COUNT(*)*1.0/COUNT(DISTINCT client_id) AS frequency,
       AVG(revenue) AS aov, SUM(revenue) AS revenue, SUM(contribution) AS contribution
FROM years
GROUP BY period;
