-- เติมช่อง ____ แล้วบันทึกไฟล์นี้
SELECT order_id,CASE WHEN amount>=200 THEN 'high' ____ 'standard' END FROM orders ORDER BY order_id
