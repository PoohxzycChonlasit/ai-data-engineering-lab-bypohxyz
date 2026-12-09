# L05 — ETL/ELT, Data Contracts, Idempotency & Reconciliation Invariants

> **เป้าหมายบทเรียน (Learning Objective)**: ออกแบบ Batch ETL Pipeline ที่เป็น **Idempotent** (รันซ้ำกี่ครั้งก็ได้ผลเดิม ไม่บวกยอดซ้ำ) และตรวจสอบ **Data Contract / Reconciliation Invariant** (`sum(gold) == sum(silver)`)

---

## 1. What, Why, When, How & Practical Use Cases
- **What**:
  - **ETL (Extract-Transform-Load)**: แปลงข้อมูลก่อนโหลดลงปลายทาง
  - **ELT (Extract-Load-Transform)**: โหลดข้อมูลดิบลง Bronze ก่อนแล้วค่อยแปลงเป็น Silver/Gold (นิยมใน Lakehouse/Warehouse)
  - **Idempotency**: การรัน pipeline ซ้ำบน input เดิมต้องได้ผลลัพธ์เท่าเดิมทุกประการ ($f(f(x)) = f(x)$ หรือ overwrite/merge ตาม key)
- **Why**: ในระบบจริง job อาจล่มแล้วถูก retry อัตโนมัติ หาก pipeline เป็นแบบ append-only โดยไม่ deduplicate ยอดขายจะเบิ้ล 2 เท่าทันที
- **Reconciliation Invariant**: ยอดเงินรวมในตาราง Gold (`sum(gold_totals)`) ต้องเท่ากับยอดเงินรวมในตาราง Silver (`sum(clean_rows)`) เสมอ — หากไม่เท่ากันแปลว่าเกิด **Join Fanout** หรือ **Silent Drop**

---

## 2. Worked Example & Type-Along
เปิด `levels/L05/example.py` พิมพ์ตามใน `levels/L05/notes.py` แล้วรัน:
```powershell
py -3.12 -B levels/L05/example.py
```

---

## 3. Guided + Independent TODO (`build_daily_summary`)
เปิด `levels/L05/exercise.py`:
- **`build_daily_summary(rows)`**:
  - รับ `list[dict]` (อาจมี `line_id` ซ้ำจากการ retry)
  - ทำ deduplication ด้วย `line_id` ก่อนคำนวณ (Idempotent!)
  - คืน `list[tuple[str, int, int]]` ของ `(day, distinct_invoices, total_revenue)` เรียงตาม `day ASC`
  - ตรวจสอบ invariant ภายในว่า `sum(total_revenue) == sum(unique_row_amounts)`

---

## 4. Check & Mastery
- รันตรวจ: `py -3.12 -B check.py L05`
- **Mastery**: อธิบายความต่างของ ETL vs ELT, Idempotency, และเหตุผลที่ต้องตรวจ Reconciliation Invariant ทุกครั้ง
