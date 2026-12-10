# เฉลย SQL-E02: DISTINCT

## คำตอบ

```sql
SELECT DISTINCT customer_id FROM orders ORDER BY customer_id
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`DISTINCT` รวม customer_id ที่ซ้ำให้เหลือค่าเดียว. `ORDER BY customer_id` กำหนดลำดับ เพราะข้อมูลซ้ำอาจมาจากหลาย order.

ตัวอย่างผลจาก fixture A:
- `('C1',)`
- `('C2',)`
- `('C3',)`
- ยังมีแถวอื่นต่อจากตัวอย่างนี้

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `ไม่จำเป็นต้อง GROUP BY`
