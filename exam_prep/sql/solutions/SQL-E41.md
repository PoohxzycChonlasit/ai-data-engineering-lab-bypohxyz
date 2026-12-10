# เฉลย SQL-E41: LAG

## คำตอบ

```sql
SELECT customer_id,order_id,LAG(amount) OVER(PARTITION BY customer_id ORDER BY order_day,order_id) previous FROM orders ORDER BY 1,order_day,order_id
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`LAG(amount)` อ่าน amount จากแถวก่อนหน้าใน partition ของ customer ตามวันและ order_id. แถวแรกของลูกค้าไม่มีแถวก่อนหน้า จึงได้ NULL.

ตัวอย่างผลจาก fixture A:
- `('C1', 101, None)`
- `('C1', 102, 100.0)`
- `('C2', 103, None)`
- ยังมีแถวอื่นต่อจากตัวอย่างนี้

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `row แรกได้ NULL`
