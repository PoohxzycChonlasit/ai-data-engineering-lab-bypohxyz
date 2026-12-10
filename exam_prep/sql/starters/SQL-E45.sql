-- เติมช่อง ____ แล้วบันทึกไฟล์นี้
SELECT store_id,SUM(amount) total FROM orders WHERE status='paid' GROUP BY store_id ____ ORDER BY total DESC,store_id
