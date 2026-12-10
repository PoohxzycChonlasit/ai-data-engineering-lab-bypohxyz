> **Status:** Supplementary synthetic practice. See `EXAM-START-HERE.md` for the current relative five-day route and 125-minute practice format.

# M02 — Mock Exam Variant B (210 นาที — Store POS & Subscriptions)

> **ข้อจำกัดความรับผิดชอบ**: แบบฝึกนี้ใช้โจทย์และข้อมูลสังเคราะห์ ไม่ใช่ข้อสอบจริงหรือเกณฑ์คะแนนขององค์กร.

## โครงสร้างข้อสอบและเกณฑ์คะแนน (100 คะแนน)
1. **Section 1 — SQL Window Running Total (65 นาที, 30 คะแนน)**: `sec1_running_total(db)` — ใช้ `SUM(amount) OVER (PARTITION BY store ORDER BY day, tx_id)` คืน `[(store, tx_id, running_total), ...]` เรียงตาม `store, day, tx_id`
2. **Section 2 — Refund-Safe Net Revenue & Quarantine (70 นาที, 35 คะแนน)**: `sec2_net_and_quarantine(rows)` — แยกแถวที่ `store` ว่างหรือ `amount` ไม่ใช่ตัวเลขเข้า `rejects` และรวมยอดสุทธิ (อนุญาตค่าลบกรณี refund) ต่อ `store` คืน `(net_by_store, reject_count)`
3. **Section 3 — Feature Scaling & Nearest Centroid Assignment (75 นาที, 35 คะแนน)**: `sec3_assign_clusters(points, centroids)` — จัดกลุ่มจุดข้อมูลแต่ละจุดเข้าหา centroid ที่ใกล้ที่สุดด้วย Euclidean Distance (tie-breaker: index น้อยกว่า) คืน `list[int]`

รันตรวจ: `py -3.12 -B check.py M02`
