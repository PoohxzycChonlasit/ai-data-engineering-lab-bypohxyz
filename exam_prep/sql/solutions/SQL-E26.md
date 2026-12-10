# เฉลย SQL-E26: CTE

## คำตอบ

```sql
WITH paid AS (SELECT * FROM orders WHERE status='paid') SELECT customer_id,SUM(amount) FROM paid GROUP BY customer_id ORDER BY 1
```

## วิธีคิดและทำงานผ่านตัวอย่าง

CTE `paid` ตั้งชื่อชุด order ที่ผ่าน status filter. query ด้านนอกจึงรวม amount ต่อ customer จาก paid rows เท่านั้น; CTE ช่วยแยกขั้น ไม่ได้เปลี่ยน grain เอง.

ตัวอย่างผลจาก fixture A:
- `('C1', 350.0)`
- `('C2', 120.0)`
- `('C3', 400.0)`

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `CTE ไม่เปลี่ยน grain`
