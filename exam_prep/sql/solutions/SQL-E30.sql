SELECT store_id,order_id,RANK() OVER(PARTITION BY store_id ORDER BY amount DESC) r FROM orders ORDER BY 1,3,2
