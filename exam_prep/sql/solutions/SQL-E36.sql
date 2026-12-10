SELECT order_id,SUM(quantity) FROM items GROUP BY order_id ORDER BY 1
