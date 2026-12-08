SELECT arm, COUNT(*) AS assigned, AVG(converted*1.0) AS conversion, AVG(revenue) AS revenue_per_assigned, AVG(contribution) AS contribution_per_assigned FROM experiments GROUP BY arm;
