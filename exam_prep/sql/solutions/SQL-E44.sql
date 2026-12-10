SELECT customer_id FROM orders WHERE status='paid' EXCEPT SELECT customer_id FROM orders WHERE status='refunded' ORDER BY 1
