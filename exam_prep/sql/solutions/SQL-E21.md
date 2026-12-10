# เฉลย SQL-E21: AVG/HAVING

## คำตอบ

```sql
SELECT store_id,AVG(amount) a FROM orders GROUP BY store_id HAVING AVG(amount)>=100 ORDER BY store_id
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`AVG(amount)` คำนวณค่าเฉลี่ยในแต่ละ store. `HAVING AVG(amount)>=100` เก็บเฉพาะกลุ่มที่ผ่าน threshold หลังรวมแล้ว.

ตัวอย่างผลจาก fixture A:
- `('S1', 143.33333333333334)`
- `('S2', 142.5)`

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `ตรวจ grain ก่อนเฉลี่ย`
