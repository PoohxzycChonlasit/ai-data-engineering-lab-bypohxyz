# Mock B answer explanations

1. SQLite `date()` รับวันและ modifier; dialect วันที่อื่นดู reference.
2. DISTINCT คืน genre ไม่ซ้ำ.
3. AND จำกัดสถานะและช่วง borrowed_days ตาม contract.
4. IN ตรวจ tier ที่อนุญาต.
5. BETWEEN รวมขอบวัน.
6. `%River%` จับข้อความภายใน title.
7. LEFT JOIN เก็บ member ไม่มี loan; COUNT key คืน 0.
8. HAVING กรอง SUM หลัง GROUP BY.
9. CASE ทำ label จากสถานะ.
10. LEFT JOIN รักษา loan ไม่มีรายละเอียด; COUNT non-NULL book key.
11. correlated AVG ผูก branch ของ outer loan.
12. NOT EXISTS หา member ที่ไม่มี loan.
13. ROW_NUMBER ให้ลำดับล่าสุด deterministic แล้วเลือกอันดับหนึ่ง.
14. explicit ROWS frame คำนวณสะสมตามวันที่และ id.
15. เริ่มจาก books และ LEFT JOIN loans เพื่อเก็บ genre ที่ไม่มียอด.
16. EXCEPT ลบสมาชิกที่มี late loan ออกจากผู้มี closed loan; Oracle ใช้ MINUS.
