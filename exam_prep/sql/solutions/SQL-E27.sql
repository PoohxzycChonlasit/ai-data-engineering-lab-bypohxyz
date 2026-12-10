SELECT customer_id FROM orders WHERE status='paid' UNION ALL SELECT customer_id FROM orders WHERE status='refunded' ORDER BY 1
