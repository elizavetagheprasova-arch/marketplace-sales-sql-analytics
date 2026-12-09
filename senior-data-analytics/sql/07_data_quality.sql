-- Core integrity checks: run before reporting. All failure counts must be zero.
-- Extended pre-analysis gate (NULLs, domain ranges, dates, cost reconciliation,
-- duplicate dimensions and review-only IQR outliers): ../python/sql_quality_benchmark.py.
-- A flagged statistical outlier is not necessarily an error; investigate before exclusion.
SELECT 'duplicate_order_id' AS check_name,COUNT(*)-COUNT(DISTINCT order_id) AS failures FROM orders UNION ALL SELECT 'orphan_client',COUNT(*) FROM orders o LEFT JOIN clients c USING(client_id) WHERE c.client_id IS NULL UNION ALL SELECT 'orphan_sku',COUNT(*) FROM orders o LEFT JOIN products p USING(sku_id) WHERE p.sku_id IS NULL UNION ALL SELECT 'revenue_mismatch',COUNT(*) FROM orders WHERE abs(revenue-qty*unit_price)>0.011 UNION ALL SELECT 'margin_mismatch',COUNT(*) FROM orders WHERE abs(contribution-(revenue-cogs-delivery_cost))>0.011;
