# คำใบ้ JavaScript แบบไล่ระดับ

1. เริ่มจาก `const seen = new Set()` สำหรับ invoice และ `const totals = new Map()` สำหรับยอดต่อ customer.
2. ปฏิเสธ `null`, boolean และ string ว่างก่อนแปลง `amount`; จากนั้นต้องผ่าน `Number.isFinite(amount)` และ `amount >= 0`.
3. ตรวจ status และ key ที่เป็น string ไม่ว่างก่อนเพิ่ม invoice ใน `seen` เพื่อไม่ให้แถว invalid จอง ID.
4. เก็บ fields ของแต่ละกลุ่มใน object แล้วเรียง `Map.values()` ตาม `customer`.
5. ใน Node function ให้ `await db.query(sql, ["settled"])` ภายใน try/catch และส่ง error เดิมเป็น Error `cause`.
