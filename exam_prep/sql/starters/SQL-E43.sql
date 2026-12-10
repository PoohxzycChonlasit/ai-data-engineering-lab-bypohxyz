-- เติมช่อง ____ แล้วบันทึกไฟล์นี้
____ s AS (SELECT store_id,AVG(amount) a FROM orders GROUP BY store_id), g AS (SELECT AVG(amount) a FROM orders) SELECT s.store_id,s.a FROM s CROSS JOIN g WHERE s.a>g.a ORDER BY 1
