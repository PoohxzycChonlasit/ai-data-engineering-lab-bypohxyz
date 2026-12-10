# เฉลย SQL-E14: CASE

## คำตอบ

```sql
SELECT order_id,CASE WHEN amount>=200 THEN 'high' ELSE 'standard' END FROM orders ORDER BY order_id
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`CASE` ตรวจ amount ทีละ order: ตั้งแต่ 200 ให้ band เป็น high มิฉะนั้นเป็น standard. เงื่อนไขเรียงตามลำดับและ branch แรกที่จริงเป็นคำตอบ.

ตัวอย่างผลจาก fixture A:
- `(101, 'standard')`
- `(102, 'high')`
- `(103, 'standard')`
- ยังมีแถวอื่นต่อจากตัวอย่างนี้

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `condition UNKNOWN ไป ELSE`
