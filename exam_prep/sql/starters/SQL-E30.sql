-- เติมช่อง ____ แล้วบันทึกไฟล์นี้
SELECT store_id,order_id,____ OVER(PARTITION BY store_id ORDER BY amount DESC) r FROM orders ORDER BY 1,3,2
