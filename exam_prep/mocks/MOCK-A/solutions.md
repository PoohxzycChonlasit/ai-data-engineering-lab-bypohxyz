# Mock A answer explanations

1. JOIN line กับ service ด้วย `service_id`, คูณ `units × price`, แล้วคืนเฉพาะ `visit_id` กับ `line_total`. ใช้ `service_id` เพื่อเรียงบรรทัดใน visit เดียวกัน; ไม่ต้องแสดง key นั้นในผลลัพธ์.
2. `DISTINCT` ตัด visitor ซ้ำจากหลาย visits.
3. `AND` ต้องให้ status และ fee ผ่านพร้อมกัน.
4. `IN` ย่อ OR หลายค่า.
5. `BETWEEN` รวมวันเริ่มและสิ้นสุด.
6. `LIKE 'C%'` ตรง prefix.
7. LEFT JOIN เก็บ visitor ทุกคน; COUNT(non-NULL visit id) ได้ศูนย์เมื่อไม่ match.
8. AVG จัดกลุ่ม clinic; HAVING กรองจำนวนแถวหลัง grouping.
9. COALESCE ใช้ค่าทดแทนเมื่อ district เป็น NULL.
10. CASE แยก fee ตาม threshold.
11. scalar subquery คำนวณค่าเฉลี่ยเดียวจากทุก visit.
12. NOT EXISTS ตรวจ anti-join โดยไม่เสี่ยง `NOT IN` กับ NULL.
13. ROW_NUMBER partition visitor; tie-break ด้วย visit_id แล้วเลือก 1.
14. SUM OVER เก็บ visit grain; ROWS frame ทำยอดสะสม.
15. LEFT JOIN เริ่ม services จึงเก็บ service ที่ไม่มี line; SUM ว่างแทนศูนย์.
16. WHERE เลือก done ก่อน GROUP BY รวมตามวัน.
