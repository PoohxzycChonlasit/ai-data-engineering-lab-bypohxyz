# เฉลย SQL-E13: COALESCE

## คำตอบ

```sql
SELECT customer_id,COALESCE(commission,0) FROM customers ORDER BY customer_id
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`COALESCE(commission,0)` คืน commission เมื่อมีค่า และคืน 0 เมื่อเป็น NULL. นี่เป็นการเลือกนโยบายแทน missing value; 0 จึงเป็นค่าทดแทนที่โจทย์กำหนด ไม่ใช่ความหมายของ NULL.

ตัวอย่างผลจาก fixture A:
- `('C1', 0)`
- `('C2', 5.0)`
- `('C3', 0)`
- ยังมีแถวอื่นต่อจากตัวอย่างนี้

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `ใช้ = NULL ไม่ได้`
