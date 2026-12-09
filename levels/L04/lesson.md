# L04 — Data Cleaning, Type Validation, Exceptions & Quarantine (Rejects)

> **เป้าหมายบทเรียน (Learning Objective)**: แยกข้อมูลดี (`clean`) ออกจากข้อมูลเสีย (`rejects`) อย่างเป็นระบบด้วย Data Quality Rules (missing values, type parsing, range checks, deduplication) โดยไม่ทิ้งข้อมูลเสียแบบเงียบ ๆ (No Silent Drop)

---

## 1. What, Why, When, How & Practical Use Cases
- **What**: การตรวจสอบและทำความสะอาดข้อมูลดิบ (Bronze → Silver) โดยแยกแถวที่ผ่านเกณฑ์ออกเป็น `clean` และเก็บแถวที่ไม่ผ่านพร้อมเหตุผล (`reason`) ไว้ใน `rejects` (Quarantine / Dead-Letter Pattern)
- **Why**: ข้อมูลจริงในองค์กรมีค่าว่าง ตัวเลขติดลบ ตัวอักษรปนในคอลัมน์ตัวเลข และแถวซ้ำซ้อน หาก pipeline พังกลางทางหรือทิ้งข้อมูลเงียบ ๆ จะทำให้ยอดเงินหายและตรวจสอบย้อนหลังไม่ได้
- **When**: ใช้ที่ด่านหน้าของทุก ETL/ELT pipeline ก่อนการ aggregate หรือส่งเข้าโมเดล ML

---

## 2. Worked Example & Type-Along
เปิด `levels/L04/example.py` พิมพ์ตามใน `levels/L04/notes.py` แล้วรัน:
```powershell
py -3.12 -B levels/L04/example.py
```

---

## 3. Guided TODO (`clean_sales`) & Independent (`dedup_and_clean`)
เปิด `levels/L04/exercise.py`:
- **`clean_sales(rows)`**: รับ `list[dict]` ตรวจสอบ:
  1. `line_id`, `quantity`, `price` ต้องแปลงเป็น `int` ได้ (`try/except (ValueError, TypeError, KeyError)`)
  2. `customer` และ `invoice` ต้องไม่ว่างหลัง `.strip()`
  3. `quantity > 0` และ `price >= 0`
  4. `line_id` ต้องไม่ซ้ำ (เก็บแถวแรกที่ถูกต้อง แถวซ้ำถัดไปส่งเข้า `rejects` ด้วยเหตุผล `"duplicate_line_id"`)
  - คืน `(clean, rejects)` โดย `clean` มี `line_id`, `quantity`, `price` เป็น `int` และ `rejects` เป็น list ของ `(row, reason)`

---

## 4. Debugging, Check & Mastery
- **Common Mistake**: ใช้ `except Exception:` กว้างเกินไปจนกลืน bug ของโค้ดตัวเอง — ควรจับเฉพาะ `(ValueError, TypeError, KeyError)`
- รันตรวจ: `py -3.12 -B check.py L04`
- **Mastery**: ผ่าน check, อธิบาย Quarantine Pattern และเหตุผลที่ไม่ควร drop ข้อมูลเสียเงียบ ๆ
