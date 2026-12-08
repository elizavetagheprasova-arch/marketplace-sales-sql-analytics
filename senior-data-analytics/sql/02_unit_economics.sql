WITH margin AS (SELECT client_id,SUM(contribution) AS observed_margin FROM orders GROUP BY client_id)
SELECT c.segment, COUNT(*) AS clients, AVG(e.acquisition_cost) AS mean_cac, SUM(m.observed_margin)/SUM(e.acquisition_cost) AS observed_margin_to_cac FROM clients c JOIN expenses e USING(client_id) JOIN margin m USING(client_id) GROUP BY c.segment;
