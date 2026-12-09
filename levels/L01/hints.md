# คำใบ้แบบไล่ระดับ (Progressive Hints — L01)

> เปิดทีละระดับเฉพาะเมื่อติดจริง ๆ แล้วกลับไปลองเขียนเองก่อนเปิดขั้นถัดไป

## โจทย์ที่ 1: `query(min_qty)`
- **Hint 1 (แนวคิด)**: ใช้ `with sql_db() as db:` แล้วดึงคอลัมน์ `line_id` และ expression `quantity * price AS amount` จากตาราง `sales`
- **Hint 2 (โครงสร้าง SQL)**: กรองด้วย `WHERE quantity >= ?` และเรียงลำดับด้วย `ORDER BY line_id`
- **Hint 3 (การส่งพารามิเตอร์)**: ใน Python tuple ที่มี 1 ค่าต้องมีเครื่องหมายจุลภาคเสมอ เช่น `db.execute(sql, (min_qty,)).fetchall()`

## โจทย์ที่ 2: `query_customer_sales(customer, min_amount)`
- **Hint 1 (แนวคิด)**: ดึง 3 คอลัมน์คือ `line_id, invoice, quantity * price AS amount`
- **Hint 2 (เงื่อนไข WHERE)**: กรอง 2 เงื่อนไขพร้อมกันด้วย `AND` คือ `WHERE customer = ? AND quantity * price >= ?` (หลีกเลี่ยงการใช้ alias `amount` ใน `WHERE` เพื่อให้ตรงมาตรฐาน MySQL)
- **Hint 3 (การเรียงลำดับและพารามิเตอร์)**: ใช้ `ORDER BY amount DESC, line_id ASC` และส่งพารามิเตอร์เป็น tuple 2 ตัว `(customer, min_amount)`

## Debugging Checklist
- คืนค่าเป็น `list` ของ `tuple` ด้วย `.fetchall()` แล้วหรือยัง?
- ลำดับของ `?` ตรงกับลำดับตัวแปรใน tuple `(customer, min_amount)` หรือไม่?
- กรณีไม่พบข้อมูล ฟังก์ชันคืน `[]` อัตโนมัติจาก `.fetchall()` (ไม่ต้องเขียน `if` แยก)
