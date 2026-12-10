# เฉลย SQL-E46: foreign key audit

## คำตอบ

```sql
SELECT o.order_id FROM orders o LEFT JOIN customers c ON c.customer_id=o.customer_id WHERE c.customer_id IS NULL ORDER BY 1
```

## วิธีคิดและทำงานผ่านตัวอย่าง

เริ่มจาก orders แล้ว LEFT JOIN customers. แถวที่ `c.customer_id IS NULL` คือ order ที่ไม่มี customer parent; INNER JOIN จะตัด orphan เหล่านี้ทิ้ง.

ตัวอย่างผลจาก fixture A:
- ไม่มีแถวใน fixture A

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `INNER JOIN ตัด orphan ทิ้ง`
