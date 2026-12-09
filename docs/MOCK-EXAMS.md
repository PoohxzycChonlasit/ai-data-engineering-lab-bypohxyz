# การออกแบบข้อสอบจำลอง 210 นาที (Mock Exam Design — Variant A & B)

> **ข้อจำกัดความรับผิดชอบ**: ข้อสอบจำลองนี้สร้างขึ้นเพื่อฝึกบริหารเวลาและความแม่นยำตามหัวข้อที่ตรวจสอบได้เท่านั้น **ไม่ใช่ข้อสอบจริงของ Gosoft/DevSkiller** และเกณฑ์ 90% รวม / 85% รายวิชาเป็นเป้าหมายภายใน ไม่ใช่เกณฑ์ผ่านของบริษัท

## 1. โครงสร้างเวลา (210 นาที / 3 ส่วน — ทำรวดเดียว ไม่ย้อนกลับ)

| ส่วน | หัวข้อหลัก | เวลาแนะนำ (สมมติ) | สัดส่วนคะแนน | เงื่อนไข |
|---|---|---:|---:|---|
| **Section 1** | SQL & Relational Logic (`SELECT`, `JOIN`, `GROUP BY`, `HAVING`, `CTE`, `WINDOW`, `NULL`) | 65 นาที | 30% | ห้ามใช้ AI / ห้ามเปิด `hints.md` หรือ `solution.py` |
| **Section 2** | Python, Data Cleaning & Deterministic ETL (CSV, types, exceptions, dedup, invariants) | 70 นาที | 35% | ตรวจด้วย automated tests + edge cases |
| **Section 3** | PySpark DataFrame, Window, RFM, StandardScaler & K-Means (หรือ Offline Logic หากไม่มี PySpark) | 75 นาที | 35% | ตรวจความถูกต้องของ grain, distinct invoice, scaling และ seed |

## 2. ความแตกต่างระหว่าง Variant A และ Variant B (Independent Inputs)
เพื่อป้องกันการจำคำตอบ (memorization) ทั้งสองชุดใช้ **Synthetic Dataset และเงื่อนไขทางธุรกิจที่ต่างกัน**:

- **Variant A (Retail E-Commerce — 18 ธ.ค. 2026)**:
  - ข้อมูล: คำสั่งซื้อร้านค้าปลีกหลายภูมิภาค มีบิลที่มีหลายบรรทัด (multi-line invoices), ลูกค้าที่ไม่มีประวัติซื้อ (`LEFT JOIN`), และแถวที่ `quantity <= 0` หรือ `price` เป็นค่าว่าง
  - โจทย์เด่น: กรองยอดสุทธิ, หา Top-2 สินค้าต่อภูมิภาคด้วย `ROW_NUMBER()`, ล้างไฟล์ CSV พร้อมแยก `rejects`, และคำนวณ RFM + K-Means (`k=3`)
- **Variant B (Subscription & Store POS — 19 ธ.ค. 2026)**:
  - ข้อมูล: ธุรกรรมหน้าร้านหลายสาขา มีคืนสินค้า (refund/negative amount), วันที่ข้ามเดือน, และรหัสลูกค้าซ้ำ (duplicate rows)
  - โจทย์เด่น: คำนวณยอดขายสะสมด้วย Window `SUM() OVER`, ป้องกัน Join Fanout, เขียน Idempotent ETL pipeline, และทำ RFM + StandardScaler + K-Means (`k=4`) พร้อมตรวจสอบความสมเหตุสมผลของ cluster

## 3. เกณฑ์ประเมินและวิธีทบทวนหลังสอบจำลอง
1. **จับเวลาจริง 210 นาที** โดยไม่เปิดเฉลยและไม่ใช้ AI ช่วยเขียนโค้ด
2. **ตรวจผลแบบ Deterministic**: รันชุดทดสอบอัตโนมัติและตรวจ edge cases ด้วยตนเอง
3. **วิเคราะห์ข้อผิดพลาด (Error Post-Mortem)**: บันทึกทุกข้อที่พลาดลงใน `progress.md` (หมวด Knowledge & Error Log) และจัดตารางซ่อมเฉพาะจุดในวันที่ 20 ธ.ค. 2026
