# เฉลย SQL-E23: EXISTS

## คำตอบ

```sql
SELECT c.customer_id FROM customers c WHERE EXISTS (SELECT 1 FROM orders o WHERE o.customer_id=c.customer_id) ORDER BY 1
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`EXISTS` เป็นจริงเมื่อ subquery พบ order อย่างน้อยหนึ่งรายการที่ customer_id ตรงกับลูกค้าปัจจุบัน. ไม่ได้เพิ่มแถวซ้ำแม้ลูกค้ามีหลาย order.

ตัวอย่างผลจาก fixture A:
- `('C1',)`
- `('C2',)`
- `('C3',)`
- ยังมีแถวอื่นต่อจากตัวอย่างนี้

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `เชื่อม outer key`
