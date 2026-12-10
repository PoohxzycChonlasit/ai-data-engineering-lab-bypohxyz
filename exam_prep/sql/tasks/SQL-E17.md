# SQL-E17 — RIGHT JOIN

**ระดับ:** กลาง  
**บริบท:** เก็บลูกค้าทุกคนไว้ฝั่งขวา  
**โจทย์:** เติม `____` ให้คืนค่าตาม contract: ผลลัพธ์เป็นแถว SQL ตามคอลัมน์ที่ query เลือก; ถ้ามี `ORDER BY` ให้ลำดับตรงตามนั้น หากไม่มี ให้เทียบเป็น unordered rows.  
**Expected behavior:** เก็บลูกค้าทุกคนไว้ฝั่งขวา; คง row grain ตามคำถามและคืนเฉพาะคอลัมน์ที่ query ระบุ.  
**Schema + sample data (SQLite):**

```sql
CREATE TABLE customers(customer_id TEXT PRIMARY KEY, region TEXT, email TEXT, commission REAL);
CREATE TABLE orders(order_id INTEGER PRIMARY KEY, customer_id TEXT, store_id TEXT, order_day TEXT, amount REAL, status TEXT, FOREIGN KEY(customer_id) REFERENCES customers(customer_id));
CREATE TABLE products(product_id TEXT PRIMARY KEY, name TEXT, category TEXT);
CREATE TABLE items(order_id INTEGER,product_id TEXT,quantity INTEGER,unit_price REAL,PRIMARY KEY(order_id,product_id), FOREIGN KEY(order_id) REFERENCES orders(order_id), FOREIGN KEY(product_id) REFERENCES products(product_id));
INSERT INTO customers VALUES ('C1','North','Alice@Example.Test',NULL),('C2','North','bob@example.test',5),('C3','South','cara@example.test',NULL),('C4','South','dee@example.test',2),('C5','East','eve@example.test',NULL);
INSERT INTO orders VALUES (101,'C1','S1','2026-12-01',100,'paid'),(102,'C1','S1','2026-12-02',250,'paid'),(103,'C2','S1','2026-12-02',80,'refunded'),(104,'C2','S2','2026-12-03',120,'paid'),(105,'C3','S2','2026-12-04',200,'paid'),(106,'C3','S2','2026-12-04',200,'paid'),(107,'C4','S2','2026-12-05',50,'pending');
INSERT INTO products VALUES ('A1','Tea','Drink'),('B1','Rice','Food'),('A2','Coffee','Drink'),('C1','Soap','Home');
INSERT INTO items VALUES (101,'A1',2,50),(101,'B1',1,30),(102,'A1',5,50),(103,'C1',2,40),(104,'B1',4,30),(105,'A2',2,100),(106,'A2',1,200);

```

**Expected output บน sample data:**
- `(101, 'C1')`
- `(102, 'C1')`
- `(103, 'C2')`
- `(104, 'C2')`
- `(105, 'C3')`
- `(106, 'C3')`
- `(107, 'C4')`
- `(None, 'C5')`

## พิมพ์ตามและทำนาย

Starter: `exam_prep/sql/starters/SQL-E17.sql`. อ่าน query จากซ้ายไปขวา: ระบุ row grain, เติมช่องว่าง, ทำนายจำนวนแถวก่อนรัน แล้วเปลี่ยนเงื่อนไข/ค่า input หนึ่งกรณี

```sql
SELECT o.order_id,c.customer_id FROM orders o ____ customers c ON c.customer_id=o.customer_id ORDER BY c.customer_id,o.order_id
```

รันจาก root: `py -3.12 -B exam_prep/sql/check.py SQL-E17 exam_prep/sql/starters/SQL-E17.sql`  
Hints แบบไล่ระดับ: (1) เก็บ unmatched ฝั่งขวา; (2) ทบทวนแนวคิด `RIGHT JOIN` ใน SQL lesson.  
กับดักที่พบบ่อย: สลับเป็น LEFT ได้; SQLite/MySQL version เช็คก่อน.  
**เกณฑ์ตรวจ:** ผลลัพธ์ต้องตรง reference บน fixture A, fixture B และ fixture ที่กลับลำดับแถวเพื่อทดสอบ tie; query ว่าง, syntax error, จำนวนแถว/ค่าไม่ตรงต้องไม่ผ่าน. SQL ที่เขียนต่างแต่ให้ผลตาม contract ผ่านได้ใน fixtures เหล่านี้; การผ่านไม่พิสูจน์ equivalence สำหรับทุก input หรือทุก dialect.
