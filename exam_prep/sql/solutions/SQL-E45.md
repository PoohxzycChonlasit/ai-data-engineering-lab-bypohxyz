# เฉลย SQL-E45: logical order

## คำตอบ

```sql
SELECT store_id,SUM(amount) total FROM orders WHERE status='paid' GROUP BY store_id HAVING SUM(amount)>100 ORDER BY total DESC,store_id
```

## วิธีคิดและทำงานผ่านตัวอย่าง

เริ่มจาก paid rows ใน `WHERE`, รวม amount ต่อ store ใน `GROUP BY`, ตัดกลุ่มที่ยอดไม่เกิน 100 ด้วย `HAVING`, แล้วเรียง total มากไปน้อยและใช้ store_id ตัดสินเมื่อ tie.

ตัวอย่างผลจาก fixture A:
- `('S2', 520.0)`
- `('S1', 350.0)`

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `SELECT เขียนก่อนแต่ประมวลทีหลัง`
