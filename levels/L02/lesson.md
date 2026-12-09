# L02 — SQL joins & aggregation

## A · Understand
JOIN จับคู่ key; INNER ตัดแถวที่ไม่ match, LEFT เก็บฝั่งซ้าย. GROUP BY ลดหลายแถวเป็นหนึ่งแถวต่อกลุ่ม. SUM ไม่รวม NULL; COALESCE แปลง NULL เป็นค่าเริ่มต้นตามนิยาม. ตรวจว่า key ตาราง customers ไม่ซ้ำ.

## B · Type Along
เปิด `example.py` พิมพ์ตามในไฟล์ notes.py ในบทนี้ (อย่าแก้ example); พิมพ์ 3 บรรทัด import/path bootstrap จาก example.py ด้วยเมื่อมี import common. รันจาก root `py -3.12 -B levels/L02/notes.py` หรือทดลอง `example.py`.

```python
from common import sql_db
with sql_db() as db:
    print(db.execute("SELECT customer, SUM(quantity*price) AS total FROM sales GROUP BY customer ORDER BY customer").fetchall())
```

ผล A=180 B=135 C=200; ไม่มี D เพราะไม่มีรายการซื้อ. หากต้องการ D ต้องเริ่มจากตาราง customers.

## C · Predict and modify
เพิ่ม HAVING ให้เหลือ total > 150; ลอง COUNT(*) เทียบ COUNT(s.invoice) สำหรับ D และ COUNT(DISTINCT invoice) สำหรับ A.

## D · Guided practice / E · Independent
คืน (customer,total) ของลูกค้าทุกคน เรียง customer โดยไม่มีการซื้อให้ 0. ใช้ LEFT JOIN, GROUP BY, COALESCE.
เปิด `exercise.py` แก้ TODO เท่านั้น. ลองเองก่อนอ่าน hints.md.

## F · Debug and check
`py -3.12 -B check.py L02`. หาก FAIL อ่านข้อผิดพลาด ตรวจชนิดข้อมูล, จำนวนแถว, key และ output contract. ห้ามแก้ test.py หรือ hardcode fixture. ไม่ต้องติดตั้ง package.

## G · Mastery
ผ่าน check แล้วเขียนอธิบาย input, processing, output, edge case หนึ่งกรณี และทำโจทย์ C โดยไม่ดูเฉลย. บันทึก progress.md. ทบทวนวันถัดไป.
