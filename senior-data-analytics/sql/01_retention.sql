WITH activity AS (SELECT DISTINCT client_id, month FROM orders),
cohorts AS (SELECT first_month, COUNT(*) AS cohort_size FROM clients GROUP BY first_month),
retained AS (SELECT c.first_month, (CAST(substr(a.month,1,4) AS INTEGER)-CAST(substr(c.first_month,1,4) AS INTEGER))*12 + CAST(substr(a.month,6,2) AS INTEGER)-CAST(substr(c.first_month,6,2) AS INTEGER) AS age, COUNT(*) AS active FROM activity a JOIN clients c USING(client_id) GROUP BY 1,2)
SELECT r.*,cohort_size,1.0*active/cohort_size AS retention FROM retained r JOIN cohorts c USING(first_month) ORDER BY 1,2;
