-- เติมช่อง ____ แล้วบันทึกไฟล์นี้
SELECT customer_id,order_id,____ OVER(PARTITION BY customer_id ORDER BY order_day,order_id) previous FROM orders ORDER BY 1,order_day,order_id
