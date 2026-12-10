# เฉลย SQL-E47: date aggregate

## คำตอบ

```sql
SELECT order_day,COUNT(*) n,SUM(amount) revenue FROM orders GROUP BY order_day ORDER BY 1
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`GROUP BY order_day` ทำหนึ่งแถวต่อวันที่มี order; `COUNT(*)` นับ order และ `SUM(amount)` รวมรายรับ. วันที่ไม่มีแถวต้นทางจะไม่ปรากฏเอง.

ตัวอย่างผลจาก fixture A:
- `('2026-12-01', 1, 100.0)`
- `('2026-12-02', 2, 330.0)`
- `('2026-12-03', 1, 120.0)`
- ยังมีแถวอื่นต่อจากตัวอย่างนี้

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `วันที่ไม่มี order ไม่ปรากฏ`
