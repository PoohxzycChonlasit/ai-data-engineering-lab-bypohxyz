# เฉลย SQL-E22: scalar subquery

## คำตอบ

```sql
SELECT order_id FROM orders WHERE amount>(SELECT AVG(amount) FROM orders) ORDER BY order_id
```

## วิธีคิดและทำงานผ่านตัวอย่าง

subquery `SELECT AVG(amount) FROM orders` คืนค่าเฉลี่ยเดียวของทุก order. query ชั้นนอกเปรียบเทียบแต่ละ amount กับค่านั้น; ถ้าไม่มีข้อมูล ค่าเฉลี่ยจะเป็น NULL และไม่มีแถวผ่าน.

ตัวอย่างผลจาก fixture A:
- `(102,)`
- `(105,)`
- `(106,)`

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `ใช้ชุดข้อมูลเดียวกัน`
