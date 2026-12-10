> **Status:** Supplementary synthetic practice. See `EXAM-START-HERE.md` for the current relative five-day route and 125-minute practice format.

# M01 — Mock Exam Variant A (210 นาที — Retail E-Commerce)

> **ข้อจำกัดความรับผิดชอบ**: แบบฝึกนี้ใช้โจทย์และข้อมูลสังเคราะห์ ไม่ใช่ข้อสอบจริงหรือเกณฑ์คะแนนขององค์กร ใช้จับเวลาเพื่อฝึกเท่านั้น.

## โครงสร้างข้อสอบและเกณฑ์คะแนน (100 คะแนน)
1. **Section 1 — SQL & Window (65 นาที, 30 คะแนน)**: `sec1_region_revenue(db)` — รวมยอดขายตาม `region` (รวม region ที่ไม่มีลูกค้าซื้อ = 0) ด้วย `LEFT JOIN` + `COALESCE` เรียงตาม `region ASC`
2. **Section 2 — Python Cleaning & Idempotent ETL (70 นาที, 35 คะแนน)**: `sec2_clean_dedup_revenue(rows)` — ตัดแถว `quantity <= 0` หรือ type ผิด, deduplicate ด้วย `order_id` (เก็บแถวแรก), คืน `{customer: total_revenue}`
3. **Section 3 — Full-History RFM & Standardization (75 นาที, 35 คะแนน)**: `sec3_rfm_scaled(rows, as_of_day)` — คำนวณ `(customer, recency, frequency, monetary)` จาก full history (distinct invoice) และคืน list ของ dict พร้อม `z_monetary` (population Z-score ของ monetary)

รันตรวจ: `py -3.12 -B check.py M01`
