# เฉลย SQL-E38: preaggregate

## คำตอบ

```sql
WITH t AS (SELECT product_id,SUM(quantity) units FROM items GROUP BY product_id) SELECT p.product_id,p.name,t.units FROM t JOIN products p USING(product_id) ORDER BY 1
```

## วิธีคิดและทำงานผ่านตัวอย่าง

CTE รวม quantity ต่อ product ก่อน แล้วจึง join ชื่อ product. การ preaggregate รักษา grain หนึ่งแถวต่อ product; `USING` เป็น syntax ที่อาจต้องปรับตาม dialect.

ตัวอย่างผลจาก fixture A:
- `('A1', 'Tea', 7)`
- `('A2', 'Coffee', 3)`
- `('B1', 'Rice', 5)`
- ยังมีแถวอื่นต่อจากตัวอย่างนี้

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `USING syntax ไม่ universal`
