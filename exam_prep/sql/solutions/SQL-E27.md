# เฉลย SQL-E27: UNION ALL

## คำตอบ

```sql
SELECT customer_id FROM orders WHERE status='paid' UNION ALL SELECT customer_id FROM orders WHERE status='refunded' ORDER BY 1
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`UNION ALL` ต่อ customer_id จาก paid และ refunded โดยเก็บค่าซ้ำไว้. ลูกค้าที่มีหลาย order หรืออยู่ทั้งสองชุดจึงอาจปรากฏหลายแถว.

ตัวอย่างผลจาก fixture A:
- `('C1',)`
- `('C1',)`
- `('C2',)`
- ยังมีแถวอื่นต่อจากตัวอย่างนี้

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `คอลัมน์ต้องเข้ากัน`
