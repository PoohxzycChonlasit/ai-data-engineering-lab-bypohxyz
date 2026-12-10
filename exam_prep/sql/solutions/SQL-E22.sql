SELECT order_id FROM orders WHERE amount>(SELECT AVG(amount) FROM orders) ORDER BY order_id
