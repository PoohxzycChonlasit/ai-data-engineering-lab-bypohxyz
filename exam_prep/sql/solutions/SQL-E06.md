# เฉลย SQL-E06: BETWEEN

## คำตอบ

```sql
SELECT order_id FROM orders WHERE order_day BETWEEN '2026-12-01' AND '2026-12-03' ORDER BY order_id
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`BETWEEN` รวมทั้งขอบเขตต้นและปลาย จึงรวมวันที่ 1, 2 และ 3 ธ.ค. หากต้องการก่อนวันที่ 4 ในคอลัมน์ timestamp ให้ใช้ช่วงปิดต้นเปิดท้ายแทน.

ตัวอย่างผลจาก fixture A:
- `(101,)`
- `(102,)`
- `(103,)`
- ยังมีแถวอื่นต่อจากตัวอย่างนี้

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `timestamp ใช้ช่วงเปิดปลาย`
