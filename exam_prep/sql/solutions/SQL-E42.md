# เฉลย SQL-E42: DENSE_RANK

## คำตอบ

```sql
WITH r AS (SELECT store_id,order_id,DENSE_RANK() OVER(PARTITION BY store_id ORDER BY amount DESC) n FROM orders) SELECT store_id,order_id FROM r WHERE n<=2 ORDER BY 1,2
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`DENSE_RANK` จัดระดับยอดในแต่ละ store โดย tie ใช้อันดับเดียวและอันดับถัดไปไม่เว้นเลข. `n<=2` จึงคืนสองระดับยอดสูงสุดและอาจได้มากกว่าสอง order.

ตัวอย่างผลจาก fixture A:
- `('S1', 101)`
- `('S1', 102)`
- `('S2', 104)`
- ยังมีแถวอื่นต่อจากตัวอย่างนี้

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `ROW_NUMBER ตัดเหลือจำนวนแถว`
