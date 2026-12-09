# Hints — A01
1. สร้าง CTE `s_agg` รวม `SUM(amount)` ต่อ `customer` จากตาราง `sales`
2. สร้าง CTE `p_agg` นับ `COUNT(*)` ต่อ `customer` จากตาราง `promos`
3. นำ `customers c` มา `LEFT JOIN s_agg` และ `LEFT JOIN p_agg` พร้อม `COALESCE(..., 0)`
