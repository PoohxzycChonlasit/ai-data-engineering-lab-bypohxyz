SELECT order_id,amount,SUM(amount) OVER(PARTITION BY store_id) total FROM orders ORDER BY order_id
