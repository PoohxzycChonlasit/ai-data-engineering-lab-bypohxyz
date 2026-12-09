-- Type these in the same training schema, then modify the conditions.
SELECT line_id, customer, quantity*price AS amount FROM lab_sales WHERE quantity >= 2 ORDER BY line_id;
SELECT c.customer, COALESCE(SUM(s.quantity*s.price),0) AS total FROM lab_customers c LEFT JOIN lab_sales s ON c.customer=s.customer GROUP BY c.customer ORDER BY c.customer;
SELECT customer, COUNT(DISTINCT invoice) AS frequency, DATEDIFF('2026-12-06',MAX(day)) AS recency_days, SUM(quantity*price) AS monetary FROM lab_sales GROUP BY customer ORDER BY customer;
WITH ranked AS (SELECT s.*, ROW_NUMBER() OVER (PARTITION BY customer ORDER BY day DESC,line_id DESC) AS rn FROM lab_sales s) SELECT customer,line_id FROM ranked WHERE rn=1 ORDER BY customer;
-- TODO: find customers whose total exceeds 150 with HAVING; add distinct invoice count and handle missing customers.
