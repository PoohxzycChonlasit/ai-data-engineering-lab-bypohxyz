SELECT customer_id FROM orders WHERE status='paid' UNION SELECT customer_id FROM orders WHERE status='refunded' ORDER BY 1
