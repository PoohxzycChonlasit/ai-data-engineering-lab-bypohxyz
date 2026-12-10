# เฉลย SQL-E16: LIMIT / order

## คำตอบ

```sql
SELECT order_id FROM orders ORDER BY amount DESC,order_id LIMIT 3
```

## วิธีคิดและทำงานผ่านตัวอย่าง

เรียงยอดจากมากไปน้อยก่อน แล้ว `LIMIT 3` จึงเลือกสาม order แรก. `order_id` ช่วยตัดสินกรณียอดเท่ากัน.

ตัวอย่างผลจาก fixture A:
- `(102,)`
- `(105,)`
- `(106,)`

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `Oracle ใช้ FETCH FIRST`
