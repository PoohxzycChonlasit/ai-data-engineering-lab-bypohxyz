SELECT customer_id,SUM(amount) FROM orders GROUP BY customer_id ORDER BY 1
