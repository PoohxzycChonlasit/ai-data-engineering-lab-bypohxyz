# SQL Code Gaps: วิธีอ่าน เติม และตรวจ query

## เป้าหมาย

SQL อ่านข้อมูลเชิงสัมพันธ์เป็นแถว/คอลัมน์. ใช้เมื่อข้อมูลอยู่ในตารางและต้องกรอง รวม เชื่อม หรือเรียง. ในโจทย์ Code Gaps ให้หาก่อนว่าหนึ่งแถวใน output แทนอะไร (grain), จากนั้นระบุ source, เงื่อนไข, การรวม และลำดับ.

## ตัวอย่างพิมพ์ตามทีละบรรทัด

```sql
SELECT customer_id, SUM(amount) AS revenue
FROM orders
WHERE status = 'paid'
GROUP BY customer_id
HAVING SUM(amount) >= 100
ORDER BY revenue DESC, customer_id ASC;
```

1. `SELECT`: คอลัมน์ผลลัพธ์และ aggregate.
2. `FROM`: ตารางที่ให้แถวต้นทาง.
3. `WHERE`: คัดแถวรายรายการก่อนรวม.
4. `GROUP BY`: หนึ่งผลลัพธ์ต่อลูกค้า.
5. `HAVING`: คัดกลุ่มจากผลรวม.
6. `ORDER BY`: กำหนดลำดับและ tie-breaker.

ทำนายก่อนรัน: paid rows ที่ยอดรวมตั้งแต่ 100 ขึ้นไป; ผลไม่เกินหนึ่งแถวต่อลูกค้า. เปลี่ยน threshold เป็น 150 แล้วรัน.

## JOIN ตัวอย่างและ fanout

```sql
SELECT c.customer_id, COUNT(o.order_id) AS orders
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id
GROUP BY c.customer_id
ORDER BY c.customer_id;
```

LEFT JOIN เก็บ customer ที่ยังไม่มี order; COUNT(order_id) จึงเป็น 0. ถ้า COUNT(*) จะนับ placeholder row เป็น 1. หากเชื่อม order ที่มีหลาย item, order หนึ่งตัวซ้ำหลายแถว; รวมยอด order ก่อน join item หรือแยก CTE. เลือก grain ให้ตรงคำถาม.

## วิธีฝึกเอง

ไฟล์ 48 task, starters และ solutions สร้างไว้แล้วใน `tasks/`, `starters/`, `solutions/`; ไม่ต้องรัน generator ก่อนเริ่มเรียน. เปิด `tasks/SQL-E01.md`, เติมช่อง `____` ใน `starters/SQL-E01.sql`, แล้วตรวจจาก root: `py -3.12 -B exam_prep/sql/check.py SQL-E01 exam_prep/sql/starters/SQL-E01.sql`. Checker เปรียบเทียบ behavior บน SQLite fixture สองชุดและอีกชุดที่กลับลำดับแถว; มันไม่พิสูจน์ equivalence สำหรับ input ทุกแบบหรือทุก dialect. เปิด hints ที่ task ระบุทีละขั้น; เฉลยมีใน `solutions/` หลังลองทำ. `build_bank.py` เป็น maintainer tool ที่เขียน task/reference outputs ใหม่; ถ้าทำงานกับสำเนาผู้เรียน ให้เก็บ starter answers แยกไว้เสมอ. Generator ปัจจุบันข้าม starter ที่มีอยู่แล้ว.

แผนลำดับ: E01–E16 พื้นฐาน; E17–E32 กลาง; E33–E48 สูง. ฝึกตามผล diagnostic ไม่ต้องทำครบทุกข้อก่อน mock. ดู [offline SQL reference](../reference/SQL.md) และ [dialect differences](../reference/DIALECTS.md).
