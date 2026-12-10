-- เติมช่อง ____ แล้วบันทึกไฟล์นี้
WITH r AS (SELECT store_id,order_id,____ OVER(PARTITION BY store_id ORDER BY amount DESC) n FROM orders) SELECT store_id,order_id FROM r WHERE n<=2 ORDER BY 1,2
