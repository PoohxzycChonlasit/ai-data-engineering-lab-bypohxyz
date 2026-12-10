# เฉลย SQL-E34: string

## คำตอบ

```sql
SELECT customer_id FROM customers WHERE LOWER(TRIM(email))='alice@example.test' ORDER BY 1
```

## วิธีคิดและทำงานผ่านตัวอย่าง

`TRIM` ตัดช่องว่างหัวท้าย แล้ว `LOWER` ทำให้การเทียบไม่สนตัวพิมพ์. ต้อง normalize ทั้งค่าคอลัมน์และค่าเปรียบเทียบ.

ตัวอย่างผลจาก fixture A:
- `('C1',)`

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `collation ต่างกัน`
