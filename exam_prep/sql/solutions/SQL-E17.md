# เฉลย SQL-E17: RIGHT JOIN

## คำตอบ

```sql
SELECT o.order_id,c.customer_id FROM orders o RIGHT JOIN customers c ON c.customer_id=o.customer_id ORDER BY c.customer_id,o.order_id
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`RIGHT JOIN` เก็บ customers ทุกคน แม้ไม่มี order; คอลัมน์ฝั่ง orders จะเป็น NULL เมื่อไม่ match. เรียงตาม customer แล้ว order เพื่อให้ order ของลูกค้าเดียวกันอยู่ติดกัน.

ตัวอย่างผลจาก fixture A:
- `(101, 'C1')`
- `(102, 'C1')`
- `(103, 'C2')`
- ยังมีแถวอื่นต่อจากตัวอย่างนี้

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `สลับเป็น LEFT ได้; SQLite/MySQL version เช็คก่อน`
