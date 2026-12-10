# เฉลย SQL-E01: SELECT / expression

## คำตอบ

```sql
SELECT order_id, quantity*unit_price AS line_total FROM items ORDER BY order_id,product_id
```

## วิธีคิดและทำงานผ่านตัวอย่าง

หนึ่งแถวใน `items` คือสินค้าใน order หนึ่งรายการ. `quantity × unit_price` จึงเป็นยอดของบรรทัดนั้น เช่น order 101 มี 2 × 50 = 100 และ 1 × 30 = 30. เรียงด้วย `order_id, product_id` เพื่อให้บรรทัดใน order เดียวกันมีลำดับแน่นอน.

ตัวอย่างผลจาก fixture A:
- `(101, 100.0)`
- `(101, 30.0)`
- `(102, 250.0)`
- ยังมีแถวอื่นต่อจากตัวอย่างนี้

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `อย่าบวกสองหน่วยคนละมิติ`
