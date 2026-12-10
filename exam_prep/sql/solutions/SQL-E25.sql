SELECT o.order_id FROM orders o WHERE amount>(SELECT AVG(x.amount) FROM orders x WHERE x.store_id=o.store_id) ORDER BY 1
