# MOCK-A — 125 นาที (ฝึกจำลอง ไม่ใช่ข้อสอบจริง)

ทำโดยไม่เปิด solutions/หรือใช้ tutor ระหว่างจับเวลา. ข้อมูลต่อไปนี้เป็น synthetic. SQL 16 ข้อใน 80 นาที (5 นาที/ข้อโดยเฉลี่ย); Python 1 ข้อใน 45 นาที. ไม่มีข้ออ้างว่าแทนโจทย์จริง.

## Schema และ data

รัน `py -3.12 -c "import sqlite3; c=sqlite3.connect(':memory:'); c.executescript(open('exam_prep/mocks/MOCK-A/schema.sql').read())"` สำหรับตรวจในเครื่อง. Schema: `visitors(visitor_id PK, district, joined_on)`, `visits(visit_id PK, visitor_id FK concept, clinic, visit_day, fee, status)`, `services(service_id PK, service_name, price)`, `visit_lines(visit_id,service_id,units; PK pair)`. Sample rows: visitors V1/V2 North, V3 South, V4 East ไม่มี visit; visits 11(V1,C1,Dec1,80,done), 12(V1,C1,Dec3,120,done), 13(V2,C1,Dec3,50,cancelled), 14(V3,C2,Dec4,200,done), 15(V3,C2,Dec4,200,done). Services X-ray=100, Check=40, Lab=60. Lines: visit 11 Check×1; 12 Lab×2; 13 Check×1; 14 X-ray×2; 15 Lab×1.

## SQL Code Gaps — 16 ข้อ / 80 นาที

ทุก query ต้องคืนคอลัมน์ตามโจทย์และ deterministic ordering ที่ระบุ. คัดลอก `starters/` ไปโฟลเดอร์คำตอบ แล้วเติมช่องว่าง Q01…Q16. ตรวจจาก root: `py -3.12 -B exam_prep/mocks/check_sql.py MOCK-A path/to/your_answers`. Schema/data อยู่ด้านบนและใน `schema.sql`.

1. **ยอด line**: คืน `(visit_id, line_total)` จาก visit_lines, units × service price เรียง visit_id,service_id. Gap: expression.
2. **ผู้มาใช้บริการ**: visitor_id ไม่ซ้ำจาก visits เรียง id. Gap: DISTINCT.
3. **วัน/สถานะ**: visit ที่ done และ fee ≥100 เรียง visit_id. Gap: predicate.
4. **เลือกสถานะ**: visit done หรือ cancelled เรียง visit_id. Gap: IN.
5. **ช่วงวัน**: visit วันที่ 1–3 ธ.ค. รวมปลายทั้งสอง เรียง id. Gap: BETWEEN.
6. **ค้น clinic**: clinic ขึ้นต้น C เรียง id. Gap: LIKE.
7. **ลูกค้าทุกคน**: visitor และจำนวน visit (รวม 0) เรียง visitor_id. Gap: LEFT JOIN + COUNT.
8. **ยอดเฉลี่ยต่อ clinic**: clinic และ AVG(fee) เฉพาะ clinic ที่มีอย่างน้อย 2 visits. Gap: GROUP BY/HAVING.
9. **fallback**: visitor_id และ district; ใช้ `COALESCE(district,'unknown')`. Gap: expression.
10. **fee band**: visit_id และ `high` เมื่อ fee≥150 มิฉะนั้น `regular`. Gap: CASE.
11. **เหนือค่าเฉลี่ย**: visit_id ที่ fee สูงกว่าค่าเฉลี่ยทุก visit. Gap: scalar subquery.
12. **ไม่มี visit**: visitor_id ที่ไม่มี visit ด้วย NOT EXISTS. Gap: correlated key.
13. **ล่าสุดต่อ visitor**: visitor_id + visit_id หนึ่งรายการล่าสุด; tie เลือก visit_id สูงสุด. Gap: ROW_NUMBER.
14. **ยอดสะสมต่อ clinic**: visit_id และ cumulative fee เรียงวันแล้ว id. Gap: SUM window frame.
15. **สรุปบริการ**: service_id, จำนวน unit รวม แม้ไม่มีการใช้ (0), เรียง id. Gap: LEFT JOIN/COALESCE.
16. **รายได้ตามวัน**: วันและ sum fee ของ done visits เท่านั้น; เรียงวัน. Gap: filter/group.

## Python Programming — 45 นาที

เติม function ใน `python_starter.py`.

**Contract:** `clinic_summary(rows, as_of)` รับ list of dicts ที่มี `visit_id, visitor_id, visit_day (YYYY-MM-DD), fee, status`; `as_of` เป็น ISO date. ข้ามแถวที่ key หาย, วันที่/จำนวนไม่ถูกต้อง, fee ที่แปลงเป็น finite `float` ไม่ได้/ติดลบ/เป็น bool/เกินช่วง float, status ไม่ใช่ `done`, หรือ visit_id ซ้ำ (เก็บแถว valid แรก). คืน list of dicts เรียง `clinic` ascending โดยมี `{clinic, visit_count, revenue, unique_visitors, days_since_latest}`; ค่า days เป็นจำนวนวันจาก visit ล่าสุดถึง as_of. Input ไม่มี `clinic` ให้ใช้ `"unknown"`. ห้ามแก้ input.

กิจกรรมก่อนรัน: ทำนายผลของตัวอย่างใน `python_tests.py`; เปลี่ยน `as_of`, เพิ่ม duplicate และวันผิดรูปแบบ. Run: `py -3.12 -B exam_prep/mocks/MOCK-A/python_tests.py exam_prep/mocks/MOCK-A/python_starter.py`.

## Rubric (สมมติ ไม่เป็นทางการ)

สมมติฐานสำหรับฝึกเท่านั้น: SQL ข้อละ 3 คะแนน = 48; Python 52 คะแนน (filter/validate 15, aggregation/distinct 15, recency/date 10, order/contract 8, edge cases 4). รวม 100. ไม่ใช่ scoring weight/cutoff ของบริษัท. เวลารวม 80+45=125 นาที.
