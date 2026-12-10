-- เติมช่อง ____ แล้วบันทึกไฟล์นี้
____ (SELECT product_id,SUM(quantity) units FROM items GROUP BY product_id) SELECT p.product_id,p.name,t.units FROM t JOIN products p USING(product_id) ORDER BY 1
