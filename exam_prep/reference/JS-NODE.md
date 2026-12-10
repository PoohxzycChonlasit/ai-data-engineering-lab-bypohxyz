# JavaScript / Node.js: เสริมเรื่องการเรียกฐานข้อมูล

หน้า assessment แสดง JavaScript และ Node.js อยู่ในรายการ SQL skills แต่ไม่ได้ยืนยันว่ามีโจทย์เขียน database connection แยก. ใช้ตัวอย่างนี้เป็นเนื้อหาเสริมสั้น ๆ หลังเรียนแกน SQL.

```js
// ตัวอย่างทั่วไป: API ของ driver และรูปแบบ placeholder ต่างกันตามฐานข้อมูล
const sql = "SELECT customer_id, SUM(amount) AS total FROM orders WHERE status = ? GROUP BY customer_id";
const [rows] = await connection.execute(sql, ["paid"]);
console.log(rows);
```

หลักสำคัญ: SQL เป็น string; ส่งค่าจากผู้ใช้แยกเป็น parameter (ห้ามต่อ string เพื่อประกอบค่า). Placeholder อาจเป็น `?`, `$1`, หรือ `:name` ตาม driver/database. ใช้ async/await หรือ Promise, ปิด/release connection ด้วย `finally`, จัดการ rejection/error และคืนผลตามรูปแบบที่ caller คาดไว้. ชื่อ method, connection pool, transaction, row result และ placeholder ขึ้นกับ driver; snippet นี้ไม่รับประกันกับ package ที่ไม่ได้ระบุ.

ก่อนสอบให้จำหลัก query/parameterization มากกว่าการติดตั้ง driver; ห้ามใส่ credential จริงในตัวอย่าง. ทดสอบเฉพาะ Node และ stub ของ `db.query`; ไม่ได้ติดตั้งหรือทดสอบ database driver จริง.
