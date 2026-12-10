-- เติมช่อง ____ แล้วบันทึกไฟล์นี้
WITH r AS (SELECT *,____ OVER(PARTITION BY customer_id ORDER BY order_day DESC,order_id DESC) rn FROM orders) SELECT customer_id,order_id FROM r WHERE rn=1 ORDER BY 1
