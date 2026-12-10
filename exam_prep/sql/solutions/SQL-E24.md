# เฉลย SQL-E24: NOT EXISTS

## คำตอบ

```sql
SELECT c.customer_id FROM customers c WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id=c.customer_id) ORDER BY 1
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`NOT EXISTS` เก็บ customer ที่ subquery หา order ที่ match ไม่พบ. วิธีนี้ทดสอบการไม่มีคู่โดยตรงและไม่ถูก NULL ในชุดด้านในทำให้ผลกลายเป็น UNKNOWN แบบ `NOT IN`.

ตัวอย่างผลจาก fixture A:
- `('C5',)`

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `NOT IN เสี่ยง NULL`
