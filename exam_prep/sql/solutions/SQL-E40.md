# เฉลย SQL-E40: conditional aggregate

## คำตอบ

```sql
SELECT customer_id,SUM(CASE WHEN status='paid' THEN 1 ELSE 0 END) paid,SUM(CASE WHEN status='refunded' THEN 1 ELSE 0 END) refunded FROM orders GROUP BY customer_id ORDER BY 1
```

## วิธีคิดและทำงานผ่านตัวอย่าง

แต่ละ `CASE` แปลงสถานะที่ตรงเป็น 1 และสถานะอื่นเป็น 0. `SUM` จึงนับ paid และ refunded แยกกันภายใน customer group.

ตัวอย่างผลจาก fixture A:
- `('C1', 2, 0)`
- `('C2', 1, 1)`
- `('C3', 2, 0)`
- ยังมีแถวอื่นต่อจากตัวอย่างนี้

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `ELSE 0 ชัดเจน`
