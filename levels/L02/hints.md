# คำใบ้แบบไล่ระดับ (Progressive Hints — L02)

## โจทย์ที่ 1: `customer_summary(min_total=0)`
- **Hint 1**: เริ่มจาก `FROM customers c LEFT JOIN sales s ON c.customer = s.customer` เพื่อให้ลูกค้าที่ไม่มีประวัติซื้อ (`D`) ยังอยู่
- **Hint 2**: ใช้ `COALESCE(SUM(s.quantity * s.price), 0)` และ `COUNT(DISTINCT s.invoice)` แล้ว `GROUP BY c.customer`
- **Hint 3**: กรองกลุ่มด้วย `HAVING COALESCE(SUM(s.quantity * s.price), 0) >= ?` และเรียง `ORDER BY c.customer`

## โจทย์ที่ 2: `latest_sale_per_customer()`
- **Hint 1**: สร้าง CTE `WITH ranked AS (SELECT customer, line_id, day, ROW_NUMBER() OVER (...) AS rn FROM sales)`
- **Hint 2**: ใน `OVER (...)` ใช้ `PARTITION BY customer ORDER BY day DESC, line_id DESC`
- **Hint 3**: ด้านนอก CTE ใช้ `SELECT customer, line_id, day FROM ranked WHERE rn = 1 ORDER BY customer`
