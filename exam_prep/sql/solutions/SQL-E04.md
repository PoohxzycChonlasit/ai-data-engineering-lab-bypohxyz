# เฉลย SQL-E04: OR / logic

## คำตอบ

```sql
SELECT order_id FROM orders WHERE amount>200 OR status='refunded' ORDER BY order_id
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`OR` คืน order ที่ยอดเกิน 200 หรือมีสถานะ refunded. แถวที่ผ่านทั้งสองด้านยังปรากฏเพียงครั้งเดียว เพราะ WHERE กรองแถว ไม่ได้รวมผลสองชุด.

ตัวอย่างผลจาก fixture A:
- `(102,)`
- `(103,)`

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `AND มี precedence สูงกว่า OR`
