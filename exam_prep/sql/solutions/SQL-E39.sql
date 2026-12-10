SELECT p.product_id FROM products p WHERE NOT EXISTS (SELECT 1 FROM items i WHERE i.product_id=p.product_id) ORDER BY 1
