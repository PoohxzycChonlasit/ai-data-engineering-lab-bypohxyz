SELECT order_id,SUM(amount) OVER(PARTITION BY store_id ORDER BY order_day,order_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) running FROM orders ORDER BY store_id,order_day,order_id
