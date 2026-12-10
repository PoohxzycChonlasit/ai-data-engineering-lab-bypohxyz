# เฉลย SQL-E36: item grain

## คำตอบ

```sql
SELECT order_id,SUM(quantity) FROM items GROUP BY order_id ORDER BY 1
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`items` มีหลายแถวต่อ order ได้. `SUM(quantity)` รวมจำนวน units ในแต่ละ order จึงได้หนึ่งผลลัพธ์ต่อ order_id.

ตัวอย่างผลจาก fixture A:
- `(101, 3)`
- `(102, 5)`
- `(103, 2)`
- ยังมีแถวอื่นต่อจากตัวอย่างนี้

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `item row ละเอียดกว่า order`
