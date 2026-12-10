SELECT store_id,SUM(amount) total FROM orders WHERE status='paid' GROUP BY store_id HAVING SUM(amount)>100 ORDER BY total DESC,store_id
