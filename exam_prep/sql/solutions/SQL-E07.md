# เฉลย SQL-E07: LIKE

## คำตอบ

```sql
SELECT product_id FROM products WHERE product_id LIKE 'A%' ORDER BY product_id
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`LIKE 'A%'` จับ product_id ที่ขึ้นต้นด้วย A. `%` แทนตัวอักษรศูนย์ตัวหรือมากกว่า; ไม่ได้หมายถึงตัวอักษร A ตรงตัวท้ายสตริง.

ตัวอย่างผลจาก fixture A:
- `('A1',)`
- `('A2',)`

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `case sensitivity ขึ้นกับ collation`
