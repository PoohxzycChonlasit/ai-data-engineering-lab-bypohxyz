# D01 — Baseline Diagnostic Assessment (30 นาที)

> ใช้ประเมินพื้นฐานก่อนเริ่มเรียน (SQL + Python + Data Quality) เพื่อจัดลำดับเวลาเรียนให้คุ้มค่าที่สุด ไม่เปิดเฉลยและไม่ใช้ AI

## เกณฑ์คะแนน (100 คะแนน)
- `sql_top_customers(db, min_total)` (40 คะแนน): SQL `LEFT JOIN` + `GROUP BY` + `HAVING`
- `clean_and_sum(rows)` (30 คะแนน): Python validation + aggregation
- `distinct_days_per_customer(rows)` (30 คะแนน): Set/Dict logic

รันตรวจ: `py -3.12 -B check.py D01`
