-- SQLite demonstration; synthetic data, not a 1C schema.
-- 1. First negative balance per SKU and warehouse; opening balance must be included in movements.
WITH balances AS (
 SELECT *, SUM(delta) OVER (PARTITION BY sku, warehouse ORDER BY event_time, id ROWS UNBOUNDED PRECEDING) AS balance
 FROM movements
), negative AS (
 SELECT *, ROW_NUMBER() OVER (PARTITION BY sku, warehouse ORDER BY event_time,id) AS rn FROM balances WHERE balance < 0
)
SELECT sku, warehouse, id, document_id, event_time, balance FROM negative WHERE rn=1 ORDER BY sku, warehouse;

-- 2. Aggregate independent one-to-many sources before joining.
WITH r AS (SELECT order_id,SUM(amount) AS received FROM receipts GROUP BY order_id),
 p AS (SELECT order_id,SUM(amount) AS paid FROM payments GROUP BY order_id)
SELECT o.id,o.amount,COALESCE(r.received,0) AS received,COALESCE(p.paid,0) AS paid,
 o.amount-COALESCE(r.received,0) AS open_receipt,o.amount-COALESCE(p.paid,0) AS open_payment,
 COALESCE(r.received,0)-COALESCE(p.paid,0) AS unpaid_received
FROM orders o LEFT JOIN r ON r.order_id=o.id LEFT JOIN p ON p.order_id=o.id ORDER BY o.id;

-- 3. Preserve plan-only and actual-only keys; keys must be non-null.
WITH p AS (SELECT period,department,SUM(amount) AS planned FROM plans GROUP BY period,department),
 a AS (SELECT period,department,SUM(amount) AS actual FROM actuals GROUP BY period,department),
 k AS (SELECT period,department FROM p UNION SELECT period,department FROM a)
SELECT k.period,k.department,p.planned,a.actual,
 COALESCE(a.actual,0)-COALESCE(p.planned,0) AS variance,
 CASE WHEN p.planned IS NOT NULL AND p.planned<>0 THEN 100.0*(COALESCE(a.actual,0)-p.planned)/p.planned END AS variance_pct
FROM k LEFT JOIN p USING(period,department) LEFT JOIN a USING(period,department)
ORDER BY k.period,k.department;
