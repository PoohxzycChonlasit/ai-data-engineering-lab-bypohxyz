# เฉลย SQL-E08: ORDER BY

## คำตอบ

```sql
SELECT order_id FROM orders ORDER BY amount DESC,order_id ASC
```

## วิธีคิดและทำงานผ่านตัวอย่าง

เรียง `amount DESC` จากยอดมากไปน้อย. เมื่อ amount เท่ากัน `order_id ASC` เป็น tie-breaker ที่ทำให้ลำดับซ้ำได้.

ตัวอย่างผลจาก fixture A:
- `(102,)`
- `(105,)`
- `(106,)`
- ยังมีแถวอื่นต่อจากตัวอย่างนี้

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `ไม่มี order โดยปริยาย`
