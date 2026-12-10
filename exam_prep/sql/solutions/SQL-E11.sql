SELECT status,SUM(amount) total FROM orders GROUP BY status ORDER BY status
