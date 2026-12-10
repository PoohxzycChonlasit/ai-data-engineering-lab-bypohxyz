SELECT customer_id,SUM(CASE WHEN status='paid' THEN 1 ELSE 0 END) paid,SUM(CASE WHEN status='refunded' THEN 1 ELSE 0 END) refunded FROM orders GROUP BY customer_id ORDER BY 1
