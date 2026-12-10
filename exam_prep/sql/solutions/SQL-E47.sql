SELECT order_day,COUNT(*) n,SUM(amount) revenue FROM orders GROUP BY order_day ORDER BY 1
