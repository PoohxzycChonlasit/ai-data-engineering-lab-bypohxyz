SELECT store_id,ROUND(AVG(amount),2) FROM orders GROUP BY store_id ORDER BY 1
