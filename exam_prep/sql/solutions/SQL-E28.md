# เฉลย SQL-E28: UNION

## คำตอบ

```sql
SELECT customer_id FROM orders WHERE status='paid' UNION SELECT customer_id FROM orders WHERE status='refunded' ORDER BY 1
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`UNION` รวม customer_id จาก paid และ refunded พร้อมตัดค่าซ้ำ. ต่างจาก `UNION ALL` ตรงที่ผลเป็นค่าที่ไม่ซ้ำ.

ตัวอย่างผลจาก fixture A:
- `('C1',)`
- `('C2',)`
- `('C3',)`

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `มีต้นทุนตัดซ้ำ`
