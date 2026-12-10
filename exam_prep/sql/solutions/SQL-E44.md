# เฉลย SQL-E44: EXCEPT

## คำตอบ

```sql
SELECT customer_id FROM orders WHERE status='paid' EXCEPT SELECT customer_id FROM orders WHERE status='refunded' ORDER BY 1
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`EXCEPT` คืน customer ที่อยู่ใน paid set แต่ไม่อยู่ใน refunded set และตัด duplicate ตาม set semantics. Oracle ใช้ `MINUS` ในหลายรุ่น; ตรวจ version ก่อนใช้ synonym.

ตัวอย่างผลจาก fixture A:
- `('C1',)`
- `('C3',)`

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `SQLite, PostgreSQL, and MySQL 8.0.31+ support EXCEPT; Oracle uses MINUS and recent releases also document EXCEPT.`
