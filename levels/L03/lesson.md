# L03 — Python Logic, Loops, Dictionaries & Pure Functions

> **เป้าหมายบทเรียน (Learning Objective)**: แปลงแนวคิด SQL `GROUP BY` และ `SUM` มาเขียนเป็น Pure Function ใน Python ด้วย `dict`, `set`, ลูป `for`, และชนิดข้อมูลที่ถูกต้อง โดยไม่มี Side Effect

---

## 1. What, Why, When, How & Practical Use Cases
- **What**: การประมวลผลข้อมูลแบบ record-by-record (`list[dict]`) ด้วยโครงสร้างข้อมูลพื้นฐานของ Python (`dict` สำหรับ O(1) lookup/aggregation, `set` สำหรับ distinct values) และการออกแบบ Pure Function (input เดิม → output เดิมเสมอ)
- **Why**: ในงาน Data Engineering และการฝึกแบบจับเวลา คุณต้องเขียนโค้ด Python ที่อ่านง่าย ทดสอบได้ และไม่พึ่งพา global state เพื่อเตรียมข้อมูลก่อนส่งเข้า Database หรือ ML Model
- **When**: ใช้เมื่อต้องสร้าง transformation logic ขนาดเล็ก-กลาง, เขียน custom validator, หรือทดสอบตรรกะทางธุรกิจแบบ deterministic ก่อนพอร์ตไป PySpark
- **Mapping SQL → Python**:
  - `WHERE` → `if ...:`
  - `GROUP BY customer` + `SUM(amount)` → `totals[c] = totals.get(c, 0) + amount`
  - `COUNT(DISTINCT invoice)` → `invoices.setdefault(c, set()).add(inv)`

---

## 2. Worked Example & Type-Along
เปิด `levels/L03/example.py` พิมพ์ตามใน `levels/L03/notes.py` แล้วรัน:
```powershell
py -3.12 -B levels/L03/example.py
```
ผลลัพธ์ที่คาดหวัง: `{'X': 25}`

---

## 3. Predict-and-Modify Activities
1. หากส่ง `rows = []` (list ว่าง) เข้าฟังก์ชัน ผลลัพธ์ควรเป็นอะไร?
2. ถ้ามีลูกค้า `"Y"` 2 แถว แถวแรก `quantity=0, price=100` แถวสอง `quantity=2, price=50` ผลรวมของ `"Y"` เป็นเท่าไร?

---

## 4. Guided TODO (`revenue_by_customer`) & Independent (`distinct_invoice_count`)
เปิด `levels/L03/exercise.py` แล้วเติม:
1. **`revenue_by_customer(rows)` (Guided)**: รับ `list[dict]` ที่มีคีย์ `customer`, `quantity`, `price` (อาจเป็น `int` หรือ `str` ตัวเลข) คืน `dict[str, int]` ของยอดรวมต่อลูกค้า
2. **`distinct_invoice_count(rows)` (Independent)**: รับ `list[dict]` ที่มีคีย์ `customer`, `invoice` คืน `dict[str, int]` ของจำนวนบิลที่ไม่ซ้ำต่อลูกค้า

---

## 5. Debugging, Check & Mastery
- **Common Mistake**: ลืมแปลง `int(r["quantity"]) * int(r["price"])` เมื่ออ่านจาก `csv.DictReader` (ซึ่งทุกค่าเป็น `str`! หากเอา `str * int` จะได้ข้อความซ้ำแทนการคูณเลข)
- รันตรวจ: `py -3.12 -B check.py L03`
- **Mastery**: ผ่าน check, อธิบายความต่างระหว่าง `dict.get()` กับ `dict.setdefault()`, และทบทวน Day +1/+3
