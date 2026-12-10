# เฉลย SQL-E11: SUM / GROUP BY

## คำตอบ

```sql
SELECT status,SUM(amount) total FROM orders GROUP BY status ORDER BY status
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`GROUP BY status` สร้างหนึ่งกลุ่มต่อสถานะ แล้ว `SUM(amount)` บวกยอดภายในกลุ่ม. ลำดับสถานะถูกกำหนดแยกด้วย `ORDER BY`.

ตัวอย่างผลจาก fixture A:
- `('paid', 870.0)`
- `('pending', 50.0)`
- `('refunded', 80.0)`

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `คอลัมน์อื่นต้องจัดกลุ่ม`
