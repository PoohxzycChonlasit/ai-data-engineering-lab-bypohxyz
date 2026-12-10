# เฉลย SQL-E32: window vs aggregate

## คำตอบ

```sql
SELECT order_id,amount,SUM(amount) OVER(PARTITION BY store_id) total FROM orders ORDER BY order_id
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`SUM(...) OVER(PARTITION BY store_id)` คำนวณยอดรวมร้านซ้ำไว้ในทุก order ของร้านนั้น จึงยังคงหนึ่งแถวต่อ order. `GROUP BY` จะยุบเหลือหนึ่งแถวต่อร้านแทน.

ตัวอย่างผลจาก fixture A:
- `(101, 100.0, 430.0)`
- `(102, 250.0, 430.0)`
- `(103, 80.0, 430.0)`
- ยังมีแถวอื่นต่อจากตัวอย่างนี้

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `GROUP BY ยุบแถว`
