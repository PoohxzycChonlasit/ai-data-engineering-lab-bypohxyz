# เฉลย SQL-E15: NULL predicate

## คำตอบ

```sql
SELECT customer_id FROM customers WHERE commission IS NULL ORDER BY customer_id
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`IS NULL` ตรวจว่า commission ไม่มีค่า. `commission = NULL` ไม่ถูกต้องตามตรรกะ SQL เพราะการเทียบกับ NULL ให้ UNKNOWN.

ตัวอย่างผลจาก fixture A:
- `('C1',)`
- `('C3',)`
- `('C5',)`

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `NULL ไม่เท่ากับ NULL`
