-- เติมช่อง ____ แล้วบันทึกไฟล์นี้
SELECT order_id,SUM(amount) OVER(PARTITION BY store_id ORDER BY order_day,order_id ____ AND CURRENT ROW) running FROM orders ORDER BY store_id,order_day,order_id
