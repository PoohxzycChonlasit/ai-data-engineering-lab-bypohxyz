SELECT store_id,AVG(amount) a FROM orders GROUP BY store_id HAVING AVG(amount)>=100 ORDER BY store_id
