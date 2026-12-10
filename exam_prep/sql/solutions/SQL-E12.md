# เฉลย SQL-E12: HAVING

## คำตอบ

```sql
SELECT region,COUNT(*) n FROM customers GROUP BY region HAVING COUNT(*)>=2 ORDER BY region
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`GROUP BY region` สร้างหนึ่งแถวต่อภูมิภาค. `HAVING COUNT(*)>=2` กรองหลังนับสมาชิกในแต่ละกลุ่ม; ใช้ `WHERE` แทนไม่ได้เพราะยังไม่มีกลุ่มให้กรอง.

ตัวอย่างผลจาก fixture A:
- `('North', 2)`
- `('South', 2)`

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `WHERE ทำก่อน group`
