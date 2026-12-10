-- เติมช่อง ____ แล้วบันทึกไฟล์นี้
SELECT p.product_id FROM products p WHERE ____ (SELECT 1 FROM items i WHERE i.product_id=p.product_id) ORDER BY 1
