# เฉลย SQL-E05: IN

## คำตอบ

```sql
SELECT order_id FROM orders WHERE status IN ('paid','pending') ORDER BY order_id
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`IN ('paid','pending')` ย่อการเทียบ status กับสองค่าด้วย OR. แถวที่สถานะเป็นค่าอื่นไม่ผ่าน.

ตัวอย่างผลจาก fixture A:
- `(101,)`
- `(102,)`
- `(104,)`
- ยังมีแถวอื่นต่อจากตัวอย่างนี้

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `NULL ไม่ตรงสมาชิกใด`
