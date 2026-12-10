# L01 — SQL Filtering, Expressions & Row Grain

> **เป้าหมายบทเรียน (Learning Objective)**: เข้าใจลำดับการทำงานจริงของ SQL (`FROM → WHERE → SELECT → ORDER BY`), คำนวณคอลัมน์ใหม่ด้วย Expression, รักษา Row Grain ให้ถูกต้อง, และเขียน Parameterized Query อย่างปลอดภัยเพื่อป้องกัน SQL Injection

---

## 1. What, Why, When, How & Practical Use Cases

- **What (คืออะไร)**: การดึงข้อมูลจากตาราง (`SELECT`), กรองแถวตามเงื่อนไข (`WHERE`), คำนวณค่าใหม่ต่อแถว (`quantity * price AS amount`), และจัดเรียงผลลัพธ์ให้คงที่ (`ORDER BY`)
- **Why (ทำไมต้องเรียนเป็นบทแรก)**: ในงาน AI Data Engineering และการฝึกแบบจับเวลา แทบทุก pipeline เริ่มจากการดึงและคัดกรองข้อมูลดิบ (Bronze → Silver) หากเข้าใจ **Row Grain** (1 แถวแทนอะไร) และ **Logical Execution Order** ผิด ผลรวมในขั้น `GROUP BY`, `JOIN`, และ `RFM` จะผิดทั้งหมด
- **When (ใช้เมื่อไร)**: ใช้ทุกครั้งที่ต้องคัดกรองข้อมูลธุรกรรม, ตัดแถวผิดปกติออก, คำนวณยอดต่อรายการ (line-item amount), หรือเตรียมข้อมูลก่อนส่งเข้า Python / PySpark
- **How (ทำอย่างไร)**: ใช้ SQL query ผ่าน `sqlite3` ในหน่วยความจำ (SQLite bridge สำหรับฝึก Standard SQL logic บนเครื่องทันที — **ไม่ใช่ MySQL จริง**; ดูข้อแตกต่างใน `docs/ENVIRONMENT.md`)
- **Practical Use Cases**:
  1. คัดกรองคำสั่งซื้อที่มีจำนวนสินค้าตั้งแต่เกณฑ์ที่กำหนด (`WHERE quantity >= ?`)
  2. คำนวณยอดเงินต่อบรรทัดใบเสร็จ (`quantity * price AS amount`) เพื่อส่งต่อให้ระบบทำรายงานหรือสร้าง feature
  3. ดึงรายการขายเฉพาะลูกค้าที่ต้องการตรวจสอบ พร้อมเรียงลำดับแบบ Deterministic (`ORDER BY line_id`)

---

## 2. First-Principles Explanation & Diagram

### 2.1 Logical Execution Order (ลำดับการทำงานจริงของ SQL)
ถึงแม้เราจะเขียน `SELECT` ขึ้นต้น แต่ Database Engine **ไม่ได้**รัน `SELECT` ก่อน! ลำดับการทำงานเชิงตรรกะคือ:

```mermaid
flowchart LR
    A["1. FROM sales<br/>(โหลดตารางและกำหนด Row Grain)"] --> B["2. WHERE quantity >= ?<br/>(กรองแถวที่ไม่ผ่านเงื่อนไขออก)"]
    B --> C["3. SELECT line_id, quantity * price AS amount<br/>(เลือกคอลัมน์และคำนวณ Expression)"]
    C --> D["4. ORDER BY line_id<br/>(เรียงลำดับผลลัพธ์ให้คงที่)"]
```

**ข้อคิดสำคัญจาก First Principles**:
1. เพราะ `WHERE` ทำงาน **ก่อน** `SELECT` คุณจึงไม่สามารถอ้างชื่อ alias `amount` ใน `WHERE` ใน Standard SQL / MySQL ได้ (ต้องเขียน `WHERE quantity * price >= ?`)
2. **Row Grain ของตาราง `sales`**: 1 แถว = 1 รายการสินค้าในบิล (`line_id` เป็น Primary Key) สังเกตว่า 1 `invoice` (`I1`) มีได้หลายแถว (`line_id` 1 และ 2)
3. **Deterministic Output**: ในระบบฐานข้อมูล หากไม่ใส่ `ORDER BY` ลำดับแถวที่คืนกลับมาอาจไม่แน่นอน จึงต้องใส่ `ORDER BY line_id` เสมอเมื่อต้องการผลลัพธ์ที่ตรวจสอบซ้ำได้ (Reproducible)

---

## 3. Syntax & Line-by-Line Type-Along Example

เปิดดูไฟล์ `levels/L01/example.py` แล้ว **พิมพ์ตามด้วยมือ** ลงในไฟล์ใหม่ชื่อ `levels/L01/notes.py` (ห้ามแก้ `example.py`):

```python
from pathlib import Path
import sys

# บรรทัดที่ 1-3: เพิ่มโฟลเดอร์รากเข้า sys.path เพื่อให้ import common ได้เมื่อรันจาก root
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from common import sql_db

# บรรทัดที่ 6: เปิด SQLite in-memory database ที่โหลด data/sales.csv และ data/customers.csv ไว้แล้ว
with sql_db() as db:
    # บรรทัดที่ 8-12: ดึง line_id และยอดเงิน (quantity * price) เฉพาะแถวที่ quantity >= 3 เรียงตาม line_id
    sql = """
        SELECT line_id, quantity * price AS amount
        FROM sales
        WHERE quantity >= 3
        ORDER BY line_id
    """
    rows = db.execute(sql).fetchall()
    print(rows)
```

รันจากโฟลเดอร์รากใน VS Code Terminal:
```powershell
py -3.12 -B levels/L01/example.py
```
**ผลลัพธ์ที่ควรได้**: `[(3, 75), (5, 200)]`
- แถว `line_id=3`: `quantity=3, price=25` → `3 * 25 = 75`
- แถว `line_id=5`: `quantity=4, price=50` → `4 * 50 = 200`

---

## 4. Predict-and-Modify Activities (ทำนายก่อนรัน!)

ทดลองแก้เฉพาะใน `levels/L01/notes.py` ของคุณ โดย **เขียนคำตอบที่คาดไว้ลงกระดาษก่อนรันทุกครั้ง**:
1. เปลี่ยน `WHERE quantity >= 3` เป็น `WHERE quantity > 2` → ผลลัพธ์เปลี่ยนหรือไม่? เพราะเหตุใด?
2. เปลี่ยน `WHERE quantity >= 3` เป็น `WHERE quantity >= 2` → มีกี่แถว และ `line_id` ใดบ้างที่เพิ่มเข้ามา?
3. เปลี่ยน `ORDER BY line_id` เป็น `ORDER BY amount DESC, line_id ASC` → แถวใดขึ้นก่อน? ทำไมการใส่ `line_id ASC` เป็นตัว tie-breaker จึงสำคัญ?
4. *(สำหรับผู้ที่มี MySQL Training Schema)* ลองรัน query แรกใน `mysql/practice.sql` เพื่อเปรียบเทียบกับ SQLite

---

## 5. Guided TODO Exercise (`query`)

เปิด `levels/L01/exercise.py` แล้วเติมฟังก์ชัน `query(min_qty)`:
- **Input**: `min_qty` (จำนวนเต็ม `int`)
- **Process**: ดึง `(line_id, amount)` จากตาราง `sales` โดย `amount = quantity * price` เฉพาะแถวที่ `quantity >= min_qty` เรียงตาม `line_id` จากน้อยไปมาก
- **Security Rule**: **ต้องใช้ Parameter Binding (`?`)** เช่น `db.execute(sql, (min_qty,))` ห้ามใช้ f-string ต่อข้อความ SQL เด็ดขาด
- **Output**: `list[tuple[int, int]]` (เช่น `[(5, 200)]` หรือ `[]` หากไม่มีแถวที่ตรงเงื่อนไข)

---

## 6. Independent Exercise (`query_customer_sales`)

ในไฟล์ `levels/L01/exercise.py` เดียวกัน เติมฟังก์ชัน `query_customer_sales(customer, min_amount)` โดยไม่ดูเฉลย:
- **Input**: `customer` (`str` เช่น `"A"`), `min_amount` (`int` เช่น `50`)
- **Process**: ดึง `(line_id, invoice, amount)` จากตาราง `sales` เฉพาะลูกค้า `customer` ที่มียอด `quantity * price >= min_amount` เรียงตาม `amount` จาก **มากไปน้อย** และหากยอดเท่ากันให้เรียงตาม `line_id` จาก **น้อยไปมาก** (`ORDER BY amount DESC, line_id ASC`)
- **Output**: `list[tuple[int, str, int]]`

---

## 7. Debugging & Edge-Case Challenges

ลองตอบคำถามเหล่านี้ก่อนรันตรวจ:
1. **Tuple 1 ตัวใน Python**: ทำไม `db.execute(sql, (min_qty))` ถึงพังด้วย `TypeError` แต่ `(min_qty,)` ถึงทำงานได้?
2. **Boundary & Empty Set**: ถ้า `min_qty = 5` (ไม่มีแถวใดตรงเงื่อนไข) ฟังก์ชันควรคืน `[]` ไม่ใช่ `None` และไม่ควร crash
3. **Alias ใน WHERE**: ถ้าเขียน `WHERE amount >= ?` ใน MySQL จะเกิด Error อะไร? (แม้ SQLite บางกรณีจะยอมให้ผ่าน แต่ในมาตรฐาน SQL/MySQL ต้องเขียน `WHERE quantity * price >= ?` เพื่อให้พอร์ตไป MySQL ได้จริง!)

รันตัวตรวจอัตโนมัติจากโฟลเดอร์ราก:
```powershell
py -3.12 -B check.py L01
```
- หากขึ้น `FAIL`: อ่านบรรทัดท้ายของ Traceback และชื่อ assertion ห้ามแก้ `test.py`
- หากติดเกิน 10 นาที: เปิด `levels/L01/hints.md` ทีละขั้น
- เปิด `levels/L01/solution.py` เฉพาะเมื่อพยายามเต็มที่แล้ว จากนั้นปิดเฉลยแล้วเขียนใหม่ด้วยตนเอง

---

## 8. Mastery Criteria & Spaced Review

ถือว่าผ่านระดับ **INDEPENDENT** ก็ต่อเมื่อครบทุกข้อ:
- [ ] `py -3.12 -B check.py L01` ผ่านโดยไม่ได้แก้ `test.py` และไม่ได้ดู `solution.py` ก่อนทำเสร็จ
- [ ] อธิบายลำดับการทำงาน `FROM → WHERE → SELECT → ORDER BY` และเหตุผลที่ใช้ `?` แทน f-string ได้ด้วยคำพูดตัวเอง
- [ ] อธิบายความแตกต่างระหว่าง SQLite bridge กับ MySQL จริงได้อย่างน้อย 2 ข้อ
- [ ] อธิบาย error ที่พบและแนวทางแก้ด้วยคำของตนเอง

**ตารางทบทวนแบบเว้นระยะ (Spaced Review)**:
- **Day +1 (พรุ่งนี้)**: ปิดโน้ตแล้วเขียน `query_customer_sales` ใหม่จากความจำภายใน 5 นาที
- **Day +3**: เชื่อมโยง `WHERE` + `ORDER BY` เข้ากับ `GROUP BY` และ `HAVING` ใน L02
- **Day +7**: เปรียบเทียบ SQL `WHERE`/`SELECT`/`ORDER BY` กับ PySpark `.filter()`/`.select()`/`.orderBy()` ใน L06
