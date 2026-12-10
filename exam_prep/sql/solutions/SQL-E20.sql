SELECT store_id,COUNT(DISTINCT status) n FROM orders GROUP BY store_id ORDER BY store_id
