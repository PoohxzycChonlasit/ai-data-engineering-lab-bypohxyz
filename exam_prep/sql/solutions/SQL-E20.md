# เฉลย SQL-E20: COUNT DISTINCT

## คำตอบ

```sql
SELECT store_id,COUNT(DISTINCT status) n FROM orders GROUP BY store_id ORDER BY store_id
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`COUNT(DISTINCT status)` นับสถานะที่ไม่ซ้ำภายในแต่ละ store โดยไม่เพิ่มจำนวนเพราะ order หลายรายการใช้สถานะเดิม. จัดกลุ่มและเรียงด้วย store_id ซึ่งเป็นคอลัมน์ที่กำหนด grain ของผลลัพธ์.

ตัวอย่างผลจาก fixture A:
- `('S1', 2)`
- `('S2', 2)`

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `COUNT(column) ข้าม NULL`
