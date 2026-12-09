# L10 — End-to-End Offline Data Mart, RFM, Standardization & Clustering Capstone

> **เป้าหมายบทเรียน (Learning Objective)**: รวมทุกทักษะตั้งแต่ Data Cleaning → Full-History RFM Feature Engineering → Z-Score Standardization → K-Means Clustering และ Reconciliation Invariants ไว้ใน Pipeline เดียวแบบ Offline (ใช้ Python stdlib / math เพื่อพิสูจน์ความเข้าใจคณิตศาสตร์โดยไม่พึ่งพา PySpark runtime)

---

## 1. What, Why, When & Mathematical Reasoning
- **RFM (Recency, Frequency, Monetary)** ต่อลูกค้า 1 ราย (`1 row per customer`):
  - **Recency ($R$)**: จำนวนวันก่อนวันอ้างอิง (`as_of_date - max(day)`) — ค่าน้อย = เพิ่งซื้อล่าสุด
  - **Frequency ($F$)**: จำนวนบิลที่ไม่ซ้ำ (`COUNT(DISTINCT invoice)`) — ห้ามนับจำนวนบรรทัดสินค้า!
  - **Monetary ($M$)**: ยอดเงินรวมตลอดประวัติ (`SUM(quantity * price)`) — ห้ามกรองเอาเฉพาะแถวล่าสุดก่อนรวมยอด!
- **ทำไมต้องทำ Standardization (Z-Score) ก่อน K-Means?**
  - K-Means ใช้ **Euclidean Distance**: $d(x, c) = \sqrt{\sum_j (x_j - c_j)^2}$
  - หาก Monetary อยู่ที่หลักร้อย-พัน แต่ Recency อยู่ที่หลักหน่วย คอลัมน์ Monetary จะกลบ Recency และ Frequency จนหมด
  - สูตร Z-Score: $z = \frac{x - \mu}{\sigma}$ (หาก $\sigma = 0$ ให้คืน `0.0` เพื่อป้องกัน `ZeroDivisionError`)

---

## 2. Worked Example & Type-Along
เปิด `levels/L10/example.py` พิมพ์ตามใน `levels/L10/notes.py` แล้วรัน:
```powershell
py -3.12 -B levels/L10/example.py
```

---

## 3. Guided + Independent Capstone (`build_rfm_mart`, `standardize_matrix`)
เปิด `levels/L10/exercise.py`:
1. **`build_rfm_mart(rows, as_of_day)`**:
   - รับ `list[dict]` และ `as_of_day` (`"YYYY-MM-DD"`)
   - คืน `list[dict]` เรียงตาม `customer ASC` โดยแต่ละ dict มีคีย์ `customer`, `recency` (`int` วัน), `frequency` (`int` distinct invoices), `monetary` (`int` ยอดรวม)
2. **`standardize_matrix(matrix)`**:
   - รับ `list[list[float]]` ขนาด $N \times D$
   - ทำ Z-score standardization รายคอลัมน์ด้วย population standard deviation ($\sigma = \sqrt{\frac{1}{N}\sum (x_i - \mu)^2}$) หาก $\sigma == 0$ คืน `0.0`

---

## 4. Check & Mastery
- รันตรวจ: `py -3.12 -B check.py L10`
- **หมายเหตุ**: การผ่าน L10 ยืนยันความเข้าใจ **คณิตศาสตร์และตรรกะของ RFM + Standardization** เท่านั้น ไม่แทนที่การรัน PySpark จริงใน L06–L09
