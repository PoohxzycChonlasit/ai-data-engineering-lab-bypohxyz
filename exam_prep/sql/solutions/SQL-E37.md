# เฉลย SQL-E37: fanout

## คำตอบ

```sql
SELECT customer_id,SUM(amount) FROM orders GROUP BY customer_id ORDER BY 1
```

## วิธีคิดและทำงานผ่านตัวอย่าง

ยอด amount อยู่ที่ grain หนึ่งแถวต่อ order. รวมจาก orders โดยตรงจึงไม่คูณยอดเมื่อ order มีหลาย item; การ join items ก่อนรวมจะทำให้เกิด fanout.

ตัวอย่างผลจาก fixture A:
- `('C1', 350.0)`
- `('C2', 200.0)`
- `('C3', 400.0)`
- ยังมีแถวอื่นต่อจากตัวอย่างนี้

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `อย่าแก้ด้วย SUM(DISTINCT amount)`
