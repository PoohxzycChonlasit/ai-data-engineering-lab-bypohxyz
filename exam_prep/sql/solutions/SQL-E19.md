# เฉลย SQL-E19: SELF JOIN

## คำตอบ

```sql
SELECT a.customer_id,b.customer_id FROM customers a JOIN customers b ON a.region=b.region AND a.customer_id<b.customer_id ORDER BY 1,2
```

## วิธีคิดและทำงานผ่านตัวอย่าง

ใช้ customers สอง alias เพื่อจับคู่ลูกค้าใน region เดียวกัน. เงื่อนไข `a.customer_id < b.customer_id` ตัดคู่ตัวเองและเลือกทิศทางเดียว จึงไม่คืนทั้ง (A,B) และ (B,A).

ตัวอย่างผลจาก fixture A:
- `('C1', 'C2')`
- `('C3', 'C4')`

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `< ป้องกันคู่ซ้ำ/จับตัวเอง`
