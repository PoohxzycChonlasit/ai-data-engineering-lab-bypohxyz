-- เติมช่อง ____ แล้วบันทึกไฟล์นี้
SELECT store_id,AVG(amount) a FROM orders GROUP BY store_id HAVING ____>=100 ORDER BY store_id
