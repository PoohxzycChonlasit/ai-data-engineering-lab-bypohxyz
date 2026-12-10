WITH paid AS (SELECT * FROM orders WHERE status='paid') SELECT customer_id,SUM(amount) FROM paid GROUP BY customer_id ORDER BY 1
