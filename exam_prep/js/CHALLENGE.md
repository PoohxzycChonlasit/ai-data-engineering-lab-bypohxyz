# JavaScript/Node.js challenge: สรุปคำสั่งซื้อแบบ async

assessment แสดง JavaScript และ Node.js เป็น skills ใน SQL section; ไม่มีหลักฐานว่ามีโจทย์แยกหรือ database connection task จริง. แบบฝึกนี้ครอบคลุมทักษะที่ถ่ายโอนได้โดยไม่เดาว่าเป็นข้อสอบ.

## Task A — array/object transformation

**แก้ไฟล์:** `starter.mjs`, function `summarizeSettled(rows)`.  
**Why:** array transformation, validation, deduplication, aggregation เป็นกลไกที่เหมือน Python data tasks.  
**Input:** array of `{invoice, customer, amount, status}`.  
**Contract:** `invoice` และ `customer` ต้องเป็น string ที่ไม่ว่างหลังตัดช่องว่าง; `amount` รับ finite number หรือ numeric string ที่ไม่ว่าง (ไม่รับ `null`, boolean, blank, NaN/Infinity, หรือติดลบ). ยอมรับเฉพาะ status `settled`; invalid row ไม่จอง invoice id; duplicate valid invoice เก็บแถว valid แรก. Return array เรียง customer พร้อม `{customer, invoice_count, revenue}`; amount ศูนย์เป็นค่าที่ valid และไม่ mutate input.  
**Run/check:** `node exam_prep/js/test.mjs`.

## Task B — async Node database boundary

เติม `async loadSettledSummary(db)`. `db.query(sql, params)` คืน Promise ที่ resolve เป็น array of rows; query ใช้ parameter แยกจาก SQL string. Return `summarizeSettled(rows)`. ถ้า query reject ให้ throw Error พร้อม message และ `cause` เดิม. Do not swallow errors.

Line-by-line mechanism อยู่ใน type-along และ solution. เปลี่ยน test rows/status, เพิ่ม duplicate/missing/NaN; ทำนายแล้วรัน. Driver จริงมี API, placeholder และ result wrapper เฉพาะตัว; ตรวจ official driver docs เมื่อทราบ driver.

## Hints

1. ใช้ `Map` สำหรับ groups และ `Set` สำหรับ invoice ids.
2. ปฏิเสธ `null`, boolean และ string ว่างก่อนแปลง; จากนั้นเช็ก `Number.isFinite(amount)`.
3. ตรวจ status, key และ amount ก่อนจด invoice ใน Set เพื่อไม่ให้ invalid row กันแถว valid ที่ตามมา.
4. `await db.query(...)` อยู่ใน try/catch; ใช้ `{ cause: error }` ส่งต่อ.

## Common mistakes

`+` บวก string แล้วต่อข้อความ (`'10' + 5`); แปลงเป็น Number. อย่าใช้ `forEach(async ...)` แล้วหวังว่าจะ await ทุก callback; ใช้ for..of หรือ `Promise.all`. อย่าต่อ user value เข้า SQL string. อย่ากลืน promise rejection.
