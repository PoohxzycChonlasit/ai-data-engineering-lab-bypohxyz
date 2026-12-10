# เฉลย SQL-E35: numeric

## คำตอบ

```sql
SELECT store_id,ROUND(AVG(amount),2) FROM orders GROUP BY store_id ORDER BY 1
```

## วิธีคิดและทำงานผ่านตัวอย่าง

จัดกลุ่มตาม store, คำนวณ `AVG(amount)` แล้ว `ROUND(...,2)` ปัดเป็นสองตำแหน่ง. ระบบเงินจริงควรกำหนดชนิด decimal และกติกาการปัดให้ตรงกับระบบงาน.

ตัวอย่างผลจาก fixture A:
- `('S1', 143.33)`
- `('S2', 142.5)`

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `เงินควร DECIMAL`
