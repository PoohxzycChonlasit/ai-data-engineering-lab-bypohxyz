SELECT i.order_id,p.name FROM items i INNER JOIN products p ON p.product_id=i.product_id ORDER BY i.order_id,i.product_id
