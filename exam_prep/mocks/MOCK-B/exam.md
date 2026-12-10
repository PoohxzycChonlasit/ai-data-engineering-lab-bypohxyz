# MOCK-B — 125 นาที (ฝึกจำลอง ไม่ใช่ข้อสอบจริง)

จับเวลา 80 นาที SQL 16 Code Gaps และ 45 นาที Python programming. ทำแยกจาก Mock A; dataset และ business problem เป็นคนละชุด. เฉลยอยู่ไฟล์ `solutions.sql`, `python_solution.py`.

## Schema / sample data

ใช้ `schema.sql`: `members(member_id PK, tier, joined_on)`, `loans(loan_id PK, member_id, branch, loan_day, borrowed_days, status)`, `books(book_id PK, title, genre)`, `loan_books(loan_id,book_id,days; PK pair)`. มี member ที่ไม่มี loan, loan ค้าง, duplicate genre และวัน tie. Sample members M1/M2 Gold, M3 Silver, M4 Basic; loans: 21(M1,B1,Dec1,2,open), 22(M1,B1,Dec3,5,closed), 23(M2,B1,Dec3,8,late), 24(M3,B2,Dec5,3,closed), 25(M3,B2,Dec5,3,closed). Books: BK1 North Wind Fiction; BK2 River History; BK3 Moon Fiction. Loan books (21,BK1,2),(22,BK2,5),(23,BK1,8),(24,BK3,3).

## SQL Code Gaps — 16 ข้อ / 80 นาที

คัดลอก `starters/` ไปโฟลเดอร์คำตอบ แล้วเติม `Q01.sql`…`Q16.sql` ให้ทำตาม contract; คำตอบต้องไม่ hardcode ตัวอย่าง. ตรวจจาก root: `py -3.12 -B exam_prep/mocks/check_sql.py MOCK-B path/to/your_answers`.

1. **วันค้าง**: `loan_id, due_day` โดย due_day = loan_day + borrowed_days; เรียง loan_id. Gap: date function.
2. **genre ไม่ซ้ำ**: genre จาก books เรียง genre. Gap: DISTINCT.
3. **late records**: loan ที่ status late และ borrowed_days > 0. Gap: AND.
4. **tier choice**: members Gold หรือ Silver. Gap: IN.
5. **loan window**: วันที่ 1–3 ธ.ค. รวมปลาย. Gap: BETWEEN.
6. **title lookup**: title มี 'River'. Gap: LIKE.
7. **member counts**: ทุก member + loans count รวม 0. Gap: LEFT JOIN.
8. **branch overdue**: branch และ SUM(borrowed_days), เฉพาะ total >=5. Gap: HAVING.
9. **late marker**: loan_id, `late` if status late else `other`. Gap: CASE.
10. **count books**: loan_id + จำนวน book rows; รวม loan ที่ไม่มีรายละเอียดเป็น 0. Gap: COALESCE/LEFT JOIN.
11. **above branch average**: loan_id ที่ borrowed_days สูงกว่าค่าเฉลี่ย branch เดียวกัน. Gap: correlated subquery.
12. **member no loan**: NOT EXISTS. Gap: correlate member_id.
13. **most recent per member**: ROW_NUMBER, tie เลือก loan_id สูงสุด. Gap: rank filter.
14. **running days**: cumulative borrowed_days by branch ordered date,loan_id; explicit ROWS frame. Gap: frame start.
15. **genre totals**: loan_books units `days` by genre; preserve genres with no loans, use zero. Gap: LEFT JOIN + aggregate.
16. **set difference**: member IDs with a closed loan but no late loan; use EXCEPT. Gap: set operator.

## Python Programming — 45 นาที

เติม `python_starter.py`: `reconcile_inventory(records, expected_by_book)` รับ records `{book_id, branch, copies}`. `copies` ต้องเป็น `int` หรือ integer-form string ที่ ≥0; ปฏิเสธ bool, float/เศษส่วน, NaN และ Infinity. ข้ามแถว key หาย, copies ไม่ valid, หรือ duplicate `(branch,book_id)` (เก็บแถว valid แรก; invalid row ไม่จอง key). รวม copies ตาม `book_id` ข้ามทุกสาขา. คืน `(actual_by_book, mismatches)` โดย mismatches เป็น list เรียง `book_id` ของ union actual/expected มี tuple `(book_id, actual, expected)` เฉพาะค่าต่างกัน; ค่าที่หายถือเป็น 0. ห้ามแก้ input.

ทำ 45 นาทีโดยไม่เปิดเฉลย. คำสั่ง: `py -3.12 -B exam_prep/mocks/MOCK-B/python_tests.py exam_prep/mocks/MOCK-B/python_starter.py`.

## Rubric — unofficial practice assumption

SQL 16×3=48. Python 52: validation/dedupe 15; aggregation/reconciliation 20; sorting/return contract 10; edge cases 7. รวม 100 สมมติสำหรับฝึกเท่านั้น ไม่ใช่ scoring weights/cutoff บริษัท.
