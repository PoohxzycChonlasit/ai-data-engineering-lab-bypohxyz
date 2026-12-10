SELECT customer_id,COALESCE(commission,0) FROM customers ORDER BY customer_id
