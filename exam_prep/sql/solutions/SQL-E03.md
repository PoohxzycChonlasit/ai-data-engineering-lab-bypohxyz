# เฉลย SQL-E03: WHERE AND

## คำตอบ

```sql
SELECT order_id FROM orders WHERE status='paid' AND amount>=100 ORDER BY order_id
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`WHERE` เลือกเฉพาะแถวที่ทั้ง `status='paid'` และ `amount>=100` เป็นจริง. `AND` หมายถึงต้องผ่านทั้งสองเงื่อนไขก่อนคืน order_id.

ตัวอย่างผลจาก fixture A:
- `(101,)`
- `(102,)`
- `(104,)`
- ยังมีแถวอื่นต่อจากตัวอย่างนี้

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `วงเล็บเมื่อผสม AND/OR`
