# เฉลย SQL-E43: multi CTE

## คำตอบ

```sql
WITH s AS (SELECT store_id,AVG(amount) a FROM orders GROUP BY store_id), g AS (SELECT AVG(amount) a FROM orders) SELECT s.store_id,s.a FROM s CROSS JOIN g WHERE s.a>g.a ORDER BY 1
```

## วิธีคิดและทำงานผ่านตัวอย่าง

CTE `s` หาค่าเฉลี่ยต่อ store; CTE `g` หาค่าเฉลี่ยจากทุก order. `CROSS JOIN` นำค่า global หนึ่งแถวมาเทียบกับทุก store โดยไม่ต้องเฉลี่ยค่าเฉลี่ยของกลุ่ม.

ตัวอย่างผลจาก fixture A:
- `('S1', 143.33333333333334)`

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `อย่าเฉลี่ยค่าเฉลี่ยของกลุ่ม`
