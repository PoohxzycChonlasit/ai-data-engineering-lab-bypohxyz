SELECT order_id,CASE WHEN amount>=200 THEN 'high' ELSE 'standard' END FROM orders ORDER BY order_id
