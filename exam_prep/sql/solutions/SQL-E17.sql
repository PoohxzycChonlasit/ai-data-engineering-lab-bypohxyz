SELECT o.order_id,c.customer_id FROM orders o RIGHT JOIN customers c ON c.customer_id=o.customer_id ORDER BY c.customer_id,o.order_id
