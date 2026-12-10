# เฉลย SQL-E31: running total

## คำตอบ

```sql
SELECT order_id,SUM(amount) OVER(PARTITION BY store_id ORDER BY order_day,order_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) running FROM orders ORDER BY store_id,order_day,order_id
```

## วิธีคิดและทำงานผ่านตัวอย่าง

window แบ่งแถวตาม store แล้วสะสม amount ตามวันและ order_id. `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` ระบุจุดเริ่มเป็นแถวแรกของ store และจุดจบเป็นแถวปัจจุบัน.

ตัวอย่างผลจาก fixture A:
- `(101, 100.0)`
- `(102, 350.0)`
- `(103, 430.0)`
- ยังมีแถวอื่นต่อจากตัวอย่างนี้

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `tie-breaker สำคัญ`
