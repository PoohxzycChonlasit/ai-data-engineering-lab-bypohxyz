# เฉลย SQL-E10: LEFT JOIN

## คำตอบ

```sql
SELECT c.customer_id,COUNT(o.order_id) n FROM customers c LEFT JOIN orders o ON o.customer_id=c.customer_id GROUP BY c.customer_id ORDER BY c.customer_id
```

## วิธีคิดและทำงานผ่านตัวอย่าง

เริ่มจาก customers แล้ว `LEFT JOIN` จึงเก็บลูกค้าที่ไม่มี order ด้วย. `COUNT(o.order_id)` นับเฉพาะค่าที่ match และไม่เป็น NULL จึงให้ศูนย์แก่ลูกค้าที่ไม่มี order; `COUNT(*)` จะนับ placeholder row.

ตัวอย่างผลจาก fixture A:
- `('C1', 2)`
- `('C2', 2)`
- `('C3', 2)`
- ยังมีแถวอื่นต่อจากตัวอย่างนี้

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `COUNT(*) นับ placeholder`
