-- เติมช่อง ____ แล้วบันทึกไฟล์นี้
SELECT o.order_id FROM orders o WHERE amount>(SELECT AVG(x.amount) FROM orders x WHERE x.store_id=____) ORDER BY 1
