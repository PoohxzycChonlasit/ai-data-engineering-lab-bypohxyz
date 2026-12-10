-- เติมช่อง ____ แล้วบันทึกไฟล์นี้
SELECT c.customer_id FROM customers c WHERE ____ (SELECT 1 FROM orders o WHERE o.customer_id=c.customer_id) ORDER BY 1
