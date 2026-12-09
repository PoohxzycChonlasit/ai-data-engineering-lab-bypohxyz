# A01 — SQL Optimization, Indexing, EXPLAIN & Join Fanout Prevention

> **ขอบเขต**: Supplementary / Advanced (เรียนหลังสอบ Gosoft หรือเมื่อพื้นฐาน L01–L02 แม่นแล้ว)

## 1. What, Why, When & Internal Mechanics
- **B-Tree Index**: โครงสร้างต้นไม้สมดุลที่ลดการค้นหาจาก Full Table Scan $O(N)$ เหลือ $O(\log N)$
- **EXPLAIN QUERY PLAN**: เครื่องมือตรวจสอบว่า Database Engine เลือกใช้ `SCAN` (อ่านทั้งตาราง) หรือ `SEARCH ... USING INDEX`
- **Join Fanout**: เกิดขึ้นเมื่อนำตาราง `fact` ไป `JOIN` กับตารางฝั่งขวาที่มี key ซ้ำหลายแถว (1-to-Many หรือ Many-to-Many) ทำให้ยอด `SUM()` เบิ้ลเกินจริง — วิธีแก้คือ **Pre-aggregate ฝั่งขวาก่อน JOIN**

## 2. Guided + Independent Exercise (`safe_customer_revenue`)
เปิด `advanced/A01/exercise.py` แล้วเขียน `safe_customer_revenue(db)`:
- ตาราง `sales` มีรายการขาย และตาราง `promos` มีโปรโมชันหลายแถวต่อลูกค้า (1-to-Many)
- หาก `JOIN` ตรง ๆ ยอดขายจะเบิ้ล (Fanout)!
- จงใช้ CTE แยก `sales_agg` และ `promo_agg` ก่อน `LEFT JOIN` คืน `[(customer, total_sales, promo_count), ...]` เรียงตาม `customer ASC`

## 3. Check
- รันตัวอย่าง: `py -3.12 -B advanced/A01/example.py`
- รันตรวจ: `py -3.12 -B check.py A01`
