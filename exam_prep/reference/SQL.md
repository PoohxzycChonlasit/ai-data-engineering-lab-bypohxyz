# SQL — quick reference

## Query shape และลำดับคิด

```sql
SELECT customer_id, SUM(amount) AS revenue
FROM orders
WHERE status IN ('paid', 'shipped') AND order_day >= '2026-01-01'
GROUP BY customer_id
HAVING SUM(amount) > 100
ORDER BY revenue DESC, customer_id ASC
LIMIT 10;
```

รูปแบบเขียน: `SELECT → FROM/JOIN → WHERE → GROUP BY → HAVING → ORDER BY → limit`. ลำดับตรรกะโดยย่อ: `FROM/JOIN → WHERE → GROUP BY/aggregate → HAVING → SELECT → DISTINCT → ORDER BY → FETCH/LIMIT`. WHERE กรองแถวก่อนรวมกลุ่ม; HAVING กรองกลุ่มหลังรวม.

`AS` ตั้ง alias ให้อ่านง่าย. `DISTINCT` ตัดแถวผลลัพธ์ซ้ำ. expression เช่น `quantity * unit_price`, `CASE WHEN condition THEN x ELSE y END`. `AND` มี precedence สูงกว่า `OR`; ใช้วงเล็บเมื่อต้องการให้อ่านชัด.

## Predicate

```sql
WHERE region = 'North' AND amount BETWEEN 10 AND 50
WHERE status IN ('paid', 'pending')
WHERE email LIKE '%@example.test'
WHERE cancelled_at IS NULL
```

`BETWEEN` รวมขอบทั้งสองด้าน. `%` แทนศูนย์ตัวขึ้นไป; `_` แทนหนึ่งตัว. `NULL` หมายถึงไม่ทราบ/ไม่มีค่า: เทียบด้วย `IS NULL`, ไม่ใช `= NULL`; logic แบบสามค่า TRUE/FALSE/UNKNOWN ทำให้ `NULL = NULL` ไม่เป็น TRUE. ใช้ `COALESCE(x, fallback)` เลือกค่าแรกที่ไม่ NULL.

## Join และ relational grain

- `INNER JOIN`: เก็บเฉพาะ key ที่จับคู่ได้.
- `LEFT JOIN`: เก็บทุกแถวด้านซ้าย; คอลัมน์ขวาเป็น NULL เมื่อไม่ match.
- `RIGHT JOIN`: เก็บด้านขวา; สลับลำดับตารางมักเขียน LEFT JOIN ให้อ่านง่ายกว่า.
- `FULL OUTER JOIN`: เก็บ matched และ unmatched ทั้งสองฝั่ง.
- self join: อ้างตารางเดิมสอง alias เช่น `employee e JOIN employee manager ON e.manager_id=manager.id`.

Primary key ระบุแถวไม่ซ้ำ; foreign key เชื่อมไป parent key. ก่อน join ให้ถามว่าแต่ละฝั่งมี key ซ้ำได้หรือไม่. ถ้า order มีหลาย item, การ join order → item ทำให้หนึ่ง order กลายเป็นหลายแถว (fanout); การ SUM ยอด order หลัง join จะนับซ้ำ. รวม item ที่ grain ปลายทางก่อน หรือรวม order แยก CTE ก่อน join. `SUM(DISTINCT amount)` ไม่ใช่วิธีแก้ทั่วไป เพราะสอง order อาจมียอดเท่ากันจริง.

## Aggregation

```sql
SELECT customer_id, COUNT(*) row_count, COUNT(refund_id) known_refunds,
       COUNT(DISTINCT order_id) orders, SUM(amount) revenue, AVG(amount) avg_amount
FROM orders
GROUP BY customer_id
HAVING SUM(amount) > 100;
```

`COUNT(*)` นับแถว; `COUNT(column)` ข้าม NULL; `COUNT(DISTINCT key)` นับค่าที่รู้จักไม่ซ้ำ. ทุก selected expression ที่ไม่ aggregate โดยทั่วไปต้องอยู่ใน GROUP BY. ใช้ `CASE` เพื่อ conditional aggregation: `SUM(CASE WHEN status='paid' THEN 1 ELSE 0 END)`.

## Subquery, CTE, sets

```sql
-- scalar subquery
WHERE amount > (SELECT AVG(amount) FROM orders)
-- correlated existence
WHERE EXISTS (SELECT 1 FROM orders o WHERE o.customer_id=c.customer_id)
-- anti-join robust to NULL in inner set
WHERE NOT EXISTS (...)
-- name an intermediate relation
WITH monthly AS (SELECT month, SUM(amount) total FROM sales GROUP BY month)
SELECT * FROM monthly WHERE total > 100;
```

Scalar subquery ต้องให้ scalar. Correlated subquery อ้าง outer row. `EXISTS` ดูว่ามีแถวหรือไม่; `NOT IN` อาจได้ UNKNOWN ทั้งชุดถ้าด้านในมี NULL. `UNION` รวมพร้อมตัด duplicate; `UNION ALL` คง duplicate; `INTERSECT` หาส่วนร่วม; `EXCEPT` หาผลต่าง (Oracle ใช้ `MINUS`, MySQL ใช้ `NOT EXISTS`/anti join).

## Window functions

```sql
SELECT customer_id, order_id, amount,
       ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_day DESC, order_id DESC) AS rn,
       SUM(amount) OVER (PARTITION BY customer_id ORDER BY order_day, order_id
          ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_total,
       LAG(amount) OVER (PARTITION BY customer_id ORDER BY order_day, order_id) AS prior_amount
FROM orders;
```

Window คำนวณข้ามแถวที่เกี่ยวข้องแต่ยังคงแต่ละ row; GROUP BY ยุบเหลือหนึ่ง row ต่อกลุ่ม. `ROW_NUMBER` ไม่ซ้ำ, `RANK` เว้นเลขเมื่อ tie, `DENSE_RANK` ไม่เว้น. กำหนด tie-breaker ให้ deterministic. Running total ระบุ frame `ROWS` ชัดเจนเพื่อหลีกเลี่ยง peer/range behavior ต่างกัน.

## Date, string, numeric

- String ที่พบบ่อย: `LOWER`, `UPPER`, `TRIM`, `LENGTH`/`CHAR_LENGTH`, `SUBSTRING`; syntax/index ต่าง dialect.
- Numeric: `ROUND(x, 2)`, `ABS(x)`, `CEILING`/`CEIL`, `FLOOR`; เก็บเงินเป็น decimal ไม่ใช่ binary float.
- Date: ใช้ ISO `YYYY-MM-DD`; filter วันและเวลาอย่างปลอดภัยด้วย `>= start AND < next_day`.
- เดือน/วันบวก, difference, formatting ใช้ syntax ต่างกัน ดู [DIALECTS.md](DIALECTS.md).

## Debug order

1. อ่าน error พร้อมบรรทัด/คอลัมน์; ตรวจ comma, alias, keyword, quote/วงเล็บ.
2. รัน `SELECT ... FROM ...` ก่อน แล้วเพิ่ม JOIN ทีละตัว.
3. ตรวจจำนวนแถวและ grain ก่อน/หลัง JOIN.
4. ทดลอง NULL, duplicate, tie, empty result และขอบเขตวัน.
5. ตรวจ WHERE vs HAVING, aggregate columns, alias scope.
6. เพิ่ม `ORDER BY` ที่รวม unique tie-breaker เมื่อโจทย์ระบุลำดับ.
