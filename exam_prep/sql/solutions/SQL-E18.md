# เฉลย SQL-E18: FULL JOIN

## คำตอบ

```sql
SELECT c.customer_id,o.order_id FROM customers c FULL OUTER JOIN orders o ON o.customer_id=c.customer_id ORDER BY c.customer_id,o.order_id
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`FULL OUTER JOIN` เก็บทั้งคู่ที่ match และแถวที่ไม่มีคู่จาก customers หรือ orders. ค่าฝั่งที่ไม่มีคู่เป็น NULL; ตรวจทั้งสองฝั่งของผล join.

ตัวอย่างผลจาก fixture A:
- `('C1', 101)`
- `('C1', 102)`
- `('C2', 103)`
- ยังมีแถวอื่นต่อจากตัวอย่างนี้

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `MySQL ใช้ LEFT UNION unmatched right`
