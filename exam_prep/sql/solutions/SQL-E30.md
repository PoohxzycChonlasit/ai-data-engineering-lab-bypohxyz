# เฉลย SQL-E30: RANK

## คำตอบ

```sql
SELECT store_id,order_id,RANK() OVER(PARTITION BY store_id ORDER BY amount DESC) r FROM orders ORDER BY 1,3,2
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`RANK` ให้ยอดที่เท่ากันได้อันดับเดียวกัน และเว้นเลขอันดับถัดไปตามจำนวน peer. `order_id` ในลำดับผลช่วยให้แถวที่ rank เท่ากันอ่านซ้ำได้ แต่ไม่ได้เปลี่ยน rank.

ตัวอย่างผลจาก fixture A:
- `('S1', 102, 1)`
- `('S1', 101, 2)`
- `('S1', 103, 3)`
- ยังมีแถวอื่นต่อจากตัวอย่างนี้

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `DENSE_RANK ไม่ข้ามเลข`
