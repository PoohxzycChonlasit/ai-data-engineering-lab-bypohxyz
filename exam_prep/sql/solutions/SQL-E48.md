# เฉลย SQL-E48: debug NULL

## คำตอบ

```sql
SELECT customer_id FROM customers WHERE commission IS NULL ORDER BY 1
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`IS NULL` เป็น predicate สำหรับ commission ที่ไม่มีค่า. `= NULL` ไม่คืน TRUE/FALSE และไม่สามารถใช้หา missing rows ได้.

ตัวอย่างผลจาก fixture A:
- `('C1',)`
- `('C3',)`
- `('C5',)`

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `= NULL ให้ UNKNOWN`
