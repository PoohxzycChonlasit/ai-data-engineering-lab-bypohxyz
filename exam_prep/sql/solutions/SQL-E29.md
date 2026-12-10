# เฉลย SQL-E29: ROW_NUMBER

## คำตอบ

```sql
WITH r AS (SELECT *,ROW_NUMBER() OVER(PARTITION BY customer_id ORDER BY order_day DESC,order_id DESC) rn FROM orders) SELECT customer_id,order_id FROM r WHERE rn=1 ORDER BY 1
```

## วิธีคิดและทำงานผ่านตัวอย่าง

CTE คำนวณ `ROW_NUMBER` แยกในแต่ละ customer และเรียงวันใหม่สุดก่อน; order_id สูงสุดตัดสินวันเดียวกัน. query ด้านนอกเลือก `rn=1` จึงเหลือ order ล่าสุดหนึ่งรายการต่อลูกค้า.

ตัวอย่างผลจาก fixture A:
- `('C1', 102)`
- `('C2', 104)`
- `('C3', 106)`
- ยังมีแถวอื่นต่อจากตัวอย่างนี้

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `tie breaker ทำ deterministic`
