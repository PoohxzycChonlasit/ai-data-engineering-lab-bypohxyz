"""Generate separate learner prompts, type-along files and teacher keys."""
from pathlib import Path
import json, sqlite3, re
from bank import TASKS, SCHEMA
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'tasks'; KEYS=ROOT/'solutions'; STARTER=ROOT/'starters'
GAPS={'10':'LEFT JOIN','17':'RIGHT JOIN','18':'FULL OUTER JOIN','26':'WITH','27':'UNION ALL','28':'UNION','29':'ROW_NUMBER()','30':'RANK()','31':'ROWS BETWEEN UNBOUNDED PRECEDING','32':'OVER(PARTITION BY store_id)','36':'SUM(quantity)','37':'SUM(amount)','38':'WITH t AS','39':'NOT EXISTS','40':"CASE WHEN status='paid' THEN 1 ELSE 0 END",'41':'LAG(amount)','42':'DENSE_RANK()','43':'WITH','44':'EXCEPT','45':'HAVING SUM(amount)>100','47':'SUM(amount)'}
EXPLANATIONS={
    '01':"หนึ่งแถวใน `items` คือสินค้าใน order หนึ่งรายการ. `quantity × unit_price` จึงเป็นยอดของบรรทัดนั้น เช่น order 101 มี 2 × 50 = 100 และ 1 × 30 = 30. เรียงด้วย `order_id, product_id` เพื่อให้บรรทัดใน order เดียวกันมีลำดับแน่นอน.",
    '02':"`DISTINCT` รวม customer_id ที่ซ้ำให้เหลือค่าเดียว. `ORDER BY customer_id` กำหนดลำดับ เพราะข้อมูลซ้ำอาจมาจากหลาย order.",
    '03':"`WHERE` เลือกเฉพาะแถวที่ทั้ง `status='paid'` และ `amount>=100` เป็นจริง. `AND` หมายถึงต้องผ่านทั้งสองเงื่อนไขก่อนคืน order_id.",
    '04':"`OR` คืน order ที่ยอดเกิน 200 หรือมีสถานะ refunded. แถวที่ผ่านทั้งสองด้านยังปรากฏเพียงครั้งเดียว เพราะ WHERE กรองแถว ไม่ได้รวมผลสองชุด.",
    '05':"`IN ('paid','pending')` ย่อการเทียบ status กับสองค่าด้วย OR. แถวที่สถานะเป็นค่าอื่นไม่ผ่าน.",
    '06':"`BETWEEN` รวมทั้งขอบเขตต้นและปลาย จึงรวมวันที่ 1, 2 และ 3 ธ.ค. หากต้องการก่อนวันที่ 4 ในคอลัมน์ timestamp ให้ใช้ช่วงปิดต้นเปิดท้ายแทน.",
    '07':"`LIKE 'A%'` จับ product_id ที่ขึ้นต้นด้วย A. `%` แทนตัวอักษรศูนย์ตัวหรือมากกว่า; ไม่ได้หมายถึงตัวอักษร A ตรงตัวท้ายสตริง.",
    '08':"เรียง `amount DESC` จากยอดมากไปน้อย. เมื่อ amount เท่ากัน `order_id ASC` เป็น tie-breaker ที่ทำให้ลำดับซ้ำได้.",
    '09':"`INNER JOIN` จับ item กับ product ที่มี product_id ตรงกัน. ผลยังอยู่ที่ grain หนึ่งแถวต่อ item และคืนชื่อสินค้า; key ที่ใช้เชื่อมไม่จำเป็นต้องอยู่ในผลลัพธ์.",
    '10':"เริ่มจาก customers แล้ว `LEFT JOIN` จึงเก็บลูกค้าที่ไม่มี order ด้วย. `COUNT(o.order_id)` นับเฉพาะค่าที่ match และไม่เป็น NULL จึงให้ศูนย์แก่ลูกค้าที่ไม่มี order; `COUNT(*)` จะนับ placeholder row.",
    '11':"`GROUP BY status` สร้างหนึ่งกลุ่มต่อสถานะ แล้ว `SUM(amount)` บวกยอดภายในกลุ่ม. ลำดับสถานะถูกกำหนดแยกด้วย `ORDER BY`.",
    '12':"`GROUP BY region` สร้างหนึ่งแถวต่อภูมิภาค. `HAVING COUNT(*)>=2` กรองหลังนับสมาชิกในแต่ละกลุ่ม; ใช้ `WHERE` แทนไม่ได้เพราะยังไม่มีกลุ่มให้กรอง.",
    '13':"`COALESCE(commission,0)` คืน commission เมื่อมีค่า และคืน 0 เมื่อเป็น NULL. นี่เป็นการเลือกนโยบายแทน missing value; 0 จึงเป็นค่าทดแทนที่โจทย์กำหนด ไม่ใช่ความหมายของ NULL.",
    '14':"`CASE` ตรวจ amount ทีละ order: ตั้งแต่ 200 ให้ band เป็น high มิฉะนั้นเป็น standard. เงื่อนไขเรียงตามลำดับและ branch แรกที่จริงเป็นคำตอบ.",
    '15':"`IS NULL` ตรวจว่า commission ไม่มีค่า. `commission = NULL` ไม่ถูกต้องตามตรรกะ SQL เพราะการเทียบกับ NULL ให้ UNKNOWN.",
    '16':"เรียงยอดจากมากไปน้อยก่อน แล้ว `LIMIT 3` จึงเลือกสาม order แรก. `order_id` ช่วยตัดสินกรณียอดเท่ากัน.",
    '17':"`RIGHT JOIN` เก็บ customers ทุกคน แม้ไม่มี order; คอลัมน์ฝั่ง orders จะเป็น NULL เมื่อไม่ match. เรียงตาม customer แล้ว order เพื่อให้ order ของลูกค้าเดียวกันอยู่ติดกัน.",
    '18':"`FULL OUTER JOIN` เก็บทั้งคู่ที่ match และแถวที่ไม่มีคู่จาก customers หรือ orders. ค่าฝั่งที่ไม่มีคู่เป็น NULL; ตรวจทั้งสองฝั่งของผล join.",
    '19':"ใช้ customers สอง alias เพื่อจับคู่ลูกค้าใน region เดียวกัน. เงื่อนไข `a.customer_id < b.customer_id` ตัดคู่ตัวเองและเลือกทิศทางเดียว จึงไม่คืนทั้ง (A,B) และ (B,A).",
    '20':"`COUNT(DISTINCT status)` นับสถานะที่ไม่ซ้ำภายในแต่ละ store โดยไม่เพิ่มจำนวนเพราะ order หลายรายการใช้สถานะเดิม. จัดกลุ่มและเรียงด้วย store_id ซึ่งเป็นคอลัมน์ที่กำหนด grain ของผลลัพธ์.",
    '21':"`AVG(amount)` คำนวณค่าเฉลี่ยในแต่ละ store. `HAVING AVG(amount)>=100` เก็บเฉพาะกลุ่มที่ผ่าน threshold หลังรวมแล้ว.",
    '22':"subquery `SELECT AVG(amount) FROM orders` คืนค่าเฉลี่ยเดียวของทุก order. query ชั้นนอกเปรียบเทียบแต่ละ amount กับค่านั้น; ถ้าไม่มีข้อมูล ค่าเฉลี่ยจะเป็น NULL และไม่มีแถวผ่าน.",
    '23':"`EXISTS` เป็นจริงเมื่อ subquery พบ order อย่างน้อยหนึ่งรายการที่ customer_id ตรงกับลูกค้าปัจจุบัน. ไม่ได้เพิ่มแถวซ้ำแม้ลูกค้ามีหลาย order.",
    '24':"`NOT EXISTS` เก็บ customer ที่ subquery หา order ที่ match ไม่พบ. วิธีนี้ทดสอบการไม่มีคู่โดยตรงและไม่ถูก NULL ในชุดด้านในทำให้ผลกลายเป็น UNKNOWN แบบ `NOT IN`.",
    '25':"subquery อ้าง `o.store_id` จากแถวชั้นนอก จึงคำนวณค่าเฉลี่ยของ store เดียวกับ order นั้น. เงื่อนไขเลือก order ที่สูงกว่าค่าเฉลี่ยกลุ่มของตน ไม่ใช่ค่าเฉลี่ยทั้งระบบ.",
    '26':"CTE `paid` ตั้งชื่อชุด order ที่ผ่าน status filter. query ด้านนอกจึงรวม amount ต่อ customer จาก paid rows เท่านั้น; CTE ช่วยแยกขั้น ไม่ได้เปลี่ยน grain เอง.",
    '27':"`UNION ALL` ต่อ customer_id จาก paid และ refunded โดยเก็บค่าซ้ำไว้. ลูกค้าที่มีหลาย order หรืออยู่ทั้งสองชุดจึงอาจปรากฏหลายแถว.",
    '28':"`UNION` รวม customer_id จาก paid และ refunded พร้อมตัดค่าซ้ำ. ต่างจาก `UNION ALL` ตรงที่ผลเป็นค่าที่ไม่ซ้ำ.",
    '29':"CTE คำนวณ `ROW_NUMBER` แยกในแต่ละ customer และเรียงวันใหม่สุดก่อน; order_id สูงสุดตัดสินวันเดียวกัน. query ด้านนอกเลือก `rn=1` จึงเหลือ order ล่าสุดหนึ่งรายการต่อลูกค้า.",
    '30':"`RANK` ให้ยอดที่เท่ากันได้อันดับเดียวกัน และเว้นเลขอันดับถัดไปตามจำนวน peer. `order_id` ในลำดับผลช่วยให้แถวที่ rank เท่ากันอ่านซ้ำได้ แต่ไม่ได้เปลี่ยน rank.",
    '31':"window แบ่งแถวตาม store แล้วสะสม amount ตามวันและ order_id. `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` ระบุจุดเริ่มเป็นแถวแรกของ store และจุดจบเป็นแถวปัจจุบัน.",
    '32':"`SUM(...) OVER(PARTITION BY store_id)` คำนวณยอดรวมร้านซ้ำไว้ในทุก order ของร้านนั้น จึงยังคงหนึ่งแถวต่อ order. `GROUP BY` จะยุบเหลือหนึ่งแถวต่อร้านแทน.",
    '33':"เงื่อนไข `>= 2026-12-01` รวมวันเริ่ม และ `< 2026-12-04` ตัดวันถัดไปออก. รูปแบบนี้รองรับ timestamp ตลอดวันที่ 1–3 โดยไม่ต้องเดาเวลาสุดท้ายของวัน.",
    '34':"`TRIM` ตัดช่องว่างหัวท้าย แล้ว `LOWER` ทำให้การเทียบไม่สนตัวพิมพ์. ต้อง normalize ทั้งค่าคอลัมน์และค่าเปรียบเทียบ.",
    '35':"จัดกลุ่มตาม store, คำนวณ `AVG(amount)` แล้ว `ROUND(...,2)` ปัดเป็นสองตำแหน่ง. ระบบเงินจริงควรกำหนดชนิด decimal และกติกาการปัดให้ตรงกับระบบงาน.",
    '36':"`items` มีหลายแถวต่อ order ได้. `SUM(quantity)` รวมจำนวน units ในแต่ละ order จึงได้หนึ่งผลลัพธ์ต่อ order_id.",
    '37':"ยอด amount อยู่ที่ grain หนึ่งแถวต่อ order. รวมจาก orders โดยตรงจึงไม่คูณยอดเมื่อ order มีหลาย item; การ join items ก่อนรวมจะทำให้เกิด fanout.",
    '38':"CTE รวม quantity ต่อ product ก่อน แล้วจึง join ชื่อ product. การ preaggregate รักษา grain หนึ่งแถวต่อ product; `USING` เป็น syntax ที่อาจต้องปรับตาม dialect.",
    '39':"สำหรับ product แต่ละตัว `NOT EXISTS` ตรวจว่ามี item ที่อ้างถึงหรือไม่. เก็บเฉพาะสินค้าที่ไม่พบรายการขาย โดยไม่เสี่ยงกับ NULL แบบ `NOT IN`.",
    '40':"แต่ละ `CASE` แปลงสถานะที่ตรงเป็น 1 และสถานะอื่นเป็น 0. `SUM` จึงนับ paid และ refunded แยกกันภายใน customer group.",
    '41':"`LAG(amount)` อ่าน amount จากแถวก่อนหน้าใน partition ของ customer ตามวันและ order_id. แถวแรกของลูกค้าไม่มีแถวก่อนหน้า จึงได้ NULL.",
    '42':"`DENSE_RANK` จัดระดับยอดในแต่ละ store โดย tie ใช้อันดับเดียวและอันดับถัดไปไม่เว้นเลข. `n<=2` จึงคืนสองระดับยอดสูงสุดและอาจได้มากกว่าสอง order.",
    '43':"CTE `s` หาค่าเฉลี่ยต่อ store; CTE `g` หาค่าเฉลี่ยจากทุก order. `CROSS JOIN` นำค่า global หนึ่งแถวมาเทียบกับทุก store โดยไม่ต้องเฉลี่ยค่าเฉลี่ยของกลุ่ม.",
    '44':"`EXCEPT` คืน customer ที่อยู่ใน paid set แต่ไม่อยู่ใน refunded set และตัด duplicate ตาม set semantics. Oracle ใช้ `MINUS` ในหลายรุ่น; ตรวจ version ก่อนใช้ synonym.",
    '45':"เริ่มจาก paid rows ใน `WHERE`, รวม amount ต่อ store ใน `GROUP BY`, ตัดกลุ่มที่ยอดไม่เกิน 100 ด้วย `HAVING`, แล้วเรียง total มากไปน้อยและใช้ store_id ตัดสินเมื่อ tie.",
    '46':"เริ่มจาก orders แล้ว LEFT JOIN customers. แถวที่ `c.customer_id IS NULL` คือ order ที่ไม่มี customer parent; INNER JOIN จะตัด orphan เหล่านี้ทิ้ง.",
    '47':"`GROUP BY order_day` ทำหนึ่งแถวต่อวันที่มี order; `COUNT(*)` นับ order และ `SUM(amount)` รวมรายรับ. วันที่ไม่มีแถวต้นทางจะไม่ปรากฏเอง.",
    '48':"`IS NULL` เป็น predicate สำหรับ commission ที่ไม่มีค่า. `= NULL` ไม่คืน TRUE/FALSE และไม่สามารถใช้หา missing rows ได้."
}
ALL_EXPECTED={}
for d in (OUT,KEYS,STARTER): d.mkdir(parents=True,exist_ok=True)
for num,level,topic,context,starter,solution,hint,trap in TASKS:
    if '____' not in starter:
        starter=starter.replace(GAPS[num],'____',1) if num in GAPS else re.sub(r'\bSELECT\b','____',starter,count=1,flags=re.I)
    db=sqlite3.connect(':memory:'); db.executescript(SCHEMA)
    expected=db.execute(solution).fetchall(); db.close()
    expected_md='\n'.join(f'- `{row}`' for row in expected) or '- (ไม่มีแถว)'
    # second fixture changes a monetary value and adds a new row to expose constants
    alt=sqlite3.connect(':memory:'); alt.executescript(SCHEMA)
    alt.execute('PRAGMA foreign_keys=OFF')
    alt.execute("UPDATE orders SET amount=amount+17 WHERE order_id=101")
    alt.execute("INSERT INTO orders VALUES (198,'C1','S1','2026-12-02',400,'paid')")
    alt.execute("INSERT INTO orders VALUES (195,'C7','S4','2026-12-02',25,'paid')")
    alt.execute("INSERT INTO orders VALUES (199,'C5','S3','2026-12-06',37,'refunded')")
    alt.execute("INSERT INTO orders VALUES (197,'C999','S9','2026-12-06',1,'pending')")
    alt.execute("UPDATE customers SET commission=11 WHERE customer_id='C1'")
    alt.execute("INSERT INTO customers VALUES ('C6','West','zoe@example.test',NULL)")
    alt.execute("INSERT INTO customers VALUES ('C7','West','new@example.test',3)")
    alt.execute("UPDATE customers SET email='alice+changed@example.test' WHERE customer_id='C1'")
    alt.execute("UPDATE items SET quantity=quantity+1 WHERE order_id=101 AND product_id='A1'")
    alt.execute("INSERT INTO products VALUES ('A0','Mug Mini','Home')")
    alt.execute("INSERT INTO products VALUES ('D1','Mug','Home')")
    alt.execute("INSERT INTO products VALUES ('E1','Unused','Misc')")
    alt.execute("INSERT INTO orders VALUES (196,'C5','S4','2026-12-06',25,'paid')")
    alt.execute("INSERT INTO items VALUES (101,'A0',1,9)")
    alt.execute("INSERT INTO items VALUES (107,'D1',3,7)")
    alt.execute("INSERT INTO items VALUES (196,'D1',1,25)")
    expected_alt=alt.execute(solution).fetchall(); alt.close()
    ALL_EXPECTED[f'SQL-E{num}']=[expected,expected_alt]
    sample_rows='\n'.join(f'- `{row!r}`' for row in expected[:3]) or '- ไม่มีแถวใน fixture A'
    if len(expected)>3: sample_rows+='\n- ยังมีแถวอื่นต่อจากตัวอย่างนี้'
    (OUT/f'SQL-E{num}.md').write_text(f'''# SQL-E{num} — {topic}

**ระดับ:** { {'B':'พื้นฐาน','M':'กลาง','A':'สูง'}[level] }  
**บริบท:** {context}  
**โจทย์:** เติม `____` ให้คืนค่าตาม contract: ผลลัพธ์เป็นแถว SQL ตามคอลัมน์ที่ query เลือก; ถ้ามี `ORDER BY` ให้ลำดับตรงตามนั้น หากไม่มี ให้เทียบเป็น unordered rows.  
**Expected behavior:** {context}; คง row grain ตามคำถามและคืนเฉพาะคอลัมน์ที่ query ระบุ.  
**Schema + sample data (SQLite):**

```sql
{SCHEMA}
```

**Expected output บน sample data:**
{expected_md}

## พิมพ์ตามและทำนาย

Starter: `exam_prep/sql/starters/SQL-E{num}.sql`. อ่าน query จากซ้ายไปขวา: ระบุ row grain, เติมช่องว่าง, ทำนายจำนวนแถวก่อนรัน แล้วเปลี่ยนเงื่อนไข/ค่า input หนึ่งกรณี

```sql
{starter}
```

รันจาก root: `py -3.12 -B exam_prep/sql/check.py SQL-E{num} exam_prep/sql/starters/SQL-E{num}.sql`  
Hints แบบไล่ระดับ: (1) {hint}; (2) ทบทวนแนวคิด `{topic}` ใน SQL lesson.  
กับดักที่พบบ่อย: {trap}.  
**เกณฑ์ตรวจ:** ผลลัพธ์ต้องตรง reference บน fixture A, fixture B และ fixture ที่กลับลำดับแถวเพื่อทดสอบ tie; query ว่าง, syntax error, จำนวนแถว/ค่าไม่ตรงต้องไม่ผ่าน. SQL ที่เขียนต่างแต่ให้ผลตาม contract ผ่านได้ใน fixtures เหล่านี้; การผ่านไม่พิสูจน์ equivalence สำหรับทุก input หรือทุก dialect.
''',encoding='utf-8')
    starter_path=STARTER/f'SQL-E{num}.sql'
    if not starter_path.exists():
        starter_path.write_text('-- เติมช่อง ____ แล้วบันทึกไฟล์นี้\n'+starter+'\n',encoding='utf-8')
    (KEYS/f'SQL-E{num}.sql').write_text(solution+'\n',encoding='utf-8')
    (KEYS/f'SQL-E{num}.md').write_text(f'''# เฉลย SQL-E{num}: {topic}

## คำตอบ

```sql
{solution}
```

## วิธีคิดและทำงานผ่านตัวอย่าง

{EXPLANATIONS[num]}

ตัวอย่างผลจาก fixture A:
{sample_rows}

คำตอบแบบ equivalent อาจผ่านเมื่อคืนแถวและ semantics ตาม contract ใน fixtures ที่ตรวจ ไม่พึ่งลำดับที่ไม่ได้ระบุ และไม่ hardcode output; ผลนี้ไม่พิสูจน์ equivalence สำหรับ input ทุกแบบ. ตรวจร่วมกับ `{trap}`
''',encoding='utf-8')
with (ROOT/'expected.json').open('w',encoding='utf-8') as f:
    json.dump(ALL_EXPECTED,f,ensure_ascii=False,indent=2)
print(f'generated {len(TASKS)} tasks; 16 each difficulty')
