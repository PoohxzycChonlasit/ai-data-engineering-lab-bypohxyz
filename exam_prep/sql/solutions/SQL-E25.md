# เฉลย SQL-E25: correlated subquery

## คำตอบ

```sql
SELECT o.order_id FROM orders o WHERE amount>(SELECT AVG(x.amount) FROM orders x WHERE x.store_id=o.store_id) ORDER BY 1
```

## วิธีคิดและทำงานผ่านตัวอย่าง

subquery อ้าง `o.store_id` จากแถวชั้นนอก จึงคำนวณค่าเฉลี่ยของ store เดียวกับ order นั้น. เงื่อนไขเลือก order ที่สูงกว่าค่าเฉลี่ยกลุ่มของตน ไม่ใช่ค่าเฉลี่ยทั้งระบบ.

ตัวอย่างผลจาก fixture A:
- `(102,)`
- `(105,)`
- `(106,)`

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `อย่าใช้ average ทั้งระบบ`
