SELECT customer_id,order_id,LAG(amount) OVER(PARTITION BY customer_id ORDER BY order_day,order_id) previous FROM orders ORDER BY 1,order_day,order_id
