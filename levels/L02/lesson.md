# L02 — SQL JOIN, GROUP BY, HAVING, NULL, CTE & Window Functions

> **เป้าหมายบทเรียน (Learning Objective)**: รวมตารางหลายตารางอย่างปลอดภัยด้วย `LEFT JOIN`, จัดกลุ่มและสรุปยอดด้วย `GROUP BY` + `HAVING`, จัดการ `NULL` ด้วย `COALESCE`, แยกตรรกะซับซ้อนด้วย `CTE (WITH)`, และจัดอันดับข้อมูลโดยไม่ยุบแถวด้วย `Window Functions` (`ROW_NUMBER() OVER`)

---

## 1. What, Why, When, How & Practical Use Cases
- **What**: การเชื่อมตาราง (`JOIN`), การรวมยอดตามกลุ่ม (`GROUP BY` + `SUM`/`COUNT(DISTINCT)`), การกรองหลังรวมยอด (`HAVING`), การจัดการค่าว่าง (`NULL`/`COALESCE`), การสร้างตารางชั่วคราว (`CTE`), และการคำนวณข้ามแถวโดยคง Row Grain เดิม (`WINDOW`)
- **Why**: ข้อมูลธุรกิจจริงถูกแยกเก็บแบบ Normalized (เช่น `customers` แยกจาก `sales`) และการฝึกแบบจับเวลา เน้นการสรุปยอดระดับลูกค้า การนับบิลไม่ซ้ำ (`COUNT(DISTINCT invoice)`) และการหาธุรกรรมล่าสุดต่อคนด้วย Window Function
- **When**:
  - ใช้ `LEFT JOIN` เมื่อต้องการรักษาลูกค้าทุกคนไว้แม้ยังไม่เคยซื้อ (เช่น ลูกค้า `D`)
  - ใช้ `WHERE` กรอง **ก่อน** รวมกลุ่ม และใช้ `HAVING` กรอง **หลัง** รวมกลุ่ม
  - ใช้ `WINDOW` (`ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)`) เมื่อต้องการดึง "แถวล่าสุดของแต่ละคน" โดยไม่เสียรายละเอียดของแถวนั้น
- **ข้อควรระวัง (Cognitive Load Tip)**: แนะนำให้ฝึก **ส่วนที่ 1 (`JOIN` + `GROUP BY` + `HAVING` + `NULL`)** ให้คล่องก่อน แล้วค่อยต่อ **ส่วนที่ 2 (`CTE` + `WINDOW`)**

---

## 2. First-Principles Explanation & Diagram

### ลำดับการทำงานจริงเมื่อมี JOIN, GROUP BY, HAVING
```mermaid
flowchart LR
    A["1. FROM & JOIN<br/>(เชื่อมตาราง; ระวัง Join Fanout!)"] --> B["2. WHERE<br/>(กรองแถวก่อนรวมกลุ่ม)"]
    B --> C["3. GROUP BY<br/>(ยุบแถวตาม key เช่น customer)"]
    C --> D["4. HAVING<br/>(กรองกลุ่มหลังคำนวณ SUM/COUNT)"]
    D --> E["5. SELECT & WINDOW<br/>(คำนวณ expression / ROW_NUMBER)"]
    E --> F["6. ORDER BY<br/>(เรียงผลลัพธ์แบบ deterministic)"]
```

- **ทำไมต้องใช้ `COALESCE(SUM(...), 0)`?**: เมื่อ `LEFT JOIN` ไม่พบแถวฝั่งขวา ค่าทุกคอลัมน์ฝั่งขวาจะเป็น `NULL` ทำให้ `SUM(NULL)` ได้ `NULL` (ไม่ใช่ `0`) ซึ่งใน SQL `NULL + 10 = NULL` และ `NULL > 0` เป็น `UNKNOWN`
- **ทำไมต้องใช้ `COUNT(DISTINCT invoice)`?**: ตาราง `sales` มี grain เป็น 1 แถวต่อรายการสินค้า หากใช้ `COUNT(*)` บิล `I1` ที่มี 2 แถวจะถูกนับเป็น 2 ครั้ง (เป็นปัญหาที่พบบ่อยเมื่อสับสนระหว่าง row grain กับ invoice grain)

---

## 3. Worked Example & Line-by-Line Type-Along

เปิด `levels/L02/example.py` แล้วพิมพ์ตามลงใน `levels/L02/notes.py` จากนั้นรัน:
```powershell
py -3.12 -B levels/L02/example.py
```
ผลลัพธ์ที่คาดหวัง: `[('A', 180), ('B', 135), ('C', 200), ('D', 0)]` (สังเกตลูกค้า `D` ที่ยังไม่เคยซื้อได้ยอด `0` เพราะใช้ `LEFT JOIN` + `COALESCE`)

---

## 4. Predict-and-Modify Activities
1. เปลี่ยน `LEFT JOIN` เป็น `INNER JOIN` ใน `notes.py` → ลูกค้าคนใดหายไป? เพราะเหตุใด?
2. เอา `COALESCE(..., 0)` ออกแล้วรัน → ค่าของลูกค้า `D` เปลี่ยนเป็นอะไรใน Python (`None` หรือ `0`)?
3. เพิ่ม `HAVING COALESCE(SUM(s.quantity * s.price), 0) >= 150` → เหลือลูกค้ากี่คน?

---

## 5. Guided TODO (`customer_summary`) & Independent Exercise (`latest_sale_per_customer`)

เปิด `levels/L02/exercise.py` แล้วเติม 2 ฟังก์ชัน:
1. **`customer_summary(min_total)` (Guided)**:
   - คืน `[(customer, total_amount, distinct_invoices), ...]` จาก `customers LEFT JOIN sales`
   - ใช้ `COALESCE(SUM(s.quantity * s.price), 0)` เป็น `total_amount` และ `COUNT(DISTINCT s.invoice)` เป็น `distinct_invoices`
   - กรองด้วย `HAVING COALESCE(SUM(s.quantity * s.price), 0) >= ?` เรียงตาม `c.customer ASC`
2. **`latest_sale_per_customer()` (Independent — CTE + Window)**:
   - ใช้ `WITH ranked AS (...)` และ `ROW_NUMBER() OVER (PARTITION BY customer ORDER BY day DESC, line_id DESC) AS rn`
   - คืน `[(customer, line_id, day), ...]` เฉพาะแถวที่ `rn = 1` เรียงตาม `customer ASC`

---

## 6. Debugging, Common Mistakes & Check
- **ข้อผิดพลาดยอดฮิต 1**: ใส่เงื่อนไข `WHERE s.quantity > 0` กับ `LEFT JOIN` จะทำให้ `LEFT JOIN` กลายเป็น `INNER JOIN` โดยไม่ตั้งใจ (เพราะ `NULL > 0` เป็นเท็จ)
- **ข้อผิดพลาดยอดฮิต 2**: ลืมใส่ `line_id DESC` เป็น tie-breaker ใน `ORDER BY day DESC, line_id DESC` เมื่อลูกค้าซื้อ 2 รายการในวันเดียวกัน
- รันตรวจ: `py -3.12 -B check.py L02` (SQLite bridge — ไม่ใช่ MySQL จริง; สคริปต์ MySQL อยู่ที่ `mysql/practice.sql`)

---

## 7. Mastery Criteria & Spaced Review
- [ ] `py -3.12 -B check.py L02` ผ่านโดยไม่แก้ `test.py`
- [ ] อธิบายความต่างของ `WHERE` vs `HAVING` และ `GROUP BY` vs `WINDOW` ได้ด้วยคำพูดตัวเอง
- [ ] ทบทวน Day +1 (เขียน `ROW_NUMBER()` จากความจำ) และ Day +3 (เชื่อมโยงกับ `L07` PySpark Window)
