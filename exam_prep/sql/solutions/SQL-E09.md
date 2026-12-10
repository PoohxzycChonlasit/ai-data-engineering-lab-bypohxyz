# เฉลย SQL-E09: INNER JOIN

## คำตอบ

```sql
SELECT i.order_id,p.name FROM items i INNER JOIN products p ON p.product_id=i.product_id ORDER BY i.order_id,i.product_id
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`INNER JOIN` จับ item กับ product ที่มี product_id ตรงกัน. ผลยังอยู่ที่ grain หนึ่งแถวต่อ item และคืนชื่อสินค้า; key ที่ใช้เชื่อมไม่จำเป็นต้องอยู่ในผลลัพธ์.

ตัวอย่างผลจาก fixture A:
- `(101, 'Tea')`
- `(101, 'Rice')`
- `(102, 'Tea')`
- ยังมีแถวอื่นต่อจากตัวอย่างนี้

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `ระบุ join key`
