-- เติมช่อง ____ แล้วบันทึกไฟล์นี้
SELECT c.customer_id,COUNT(o.order_id) n FROM customers c ____ orders o ON o.customer_id=c.customer_id GROUP BY c.customer_id ORDER BY c.customer_id
