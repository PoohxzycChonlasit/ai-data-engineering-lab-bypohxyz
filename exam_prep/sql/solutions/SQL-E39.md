# เฉลย SQL-E39: anti join

## คำตอบ

```sql
SELECT p.product_id FROM products p WHERE NOT EXISTS (SELECT 1 FROM items i WHERE i.product_id=p.product_id) ORDER BY 1
```

## วิธีคิดและทำงานผ่านตัวอย่าง

สำหรับ product แต่ละตัว `NOT EXISTS` ตรวจว่ามี item ที่อ้างถึงหรือไม่. เก็บเฉพาะสินค้าที่ไม่พบรายการขาย โดยไม่เสี่ยงกับ NULL แบบ `NOT IN`.

ตัวอย่างผลจาก fixture A:
- ไม่มีแถวใน fixture A

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `ระวัง NOT IN/NULL`
