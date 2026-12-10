-- Used only for disposable local practice databases.
PRAGMA foreign_keys=ON;
CREATE TABLE customers(customer_id TEXT PRIMARY KEY,region TEXT,email TEXT,commission REAL);
CREATE TABLE orders(order_id INTEGER PRIMARY KEY,customer_id TEXT,store_id TEXT,order_day TEXT,amount REAL,status TEXT);
CREATE TABLE products(product_id TEXT PRIMARY KEY,name TEXT,category TEXT);
CREATE TABLE items(order_id INTEGER,product_id TEXT,quantity INTEGER,unit_price REAL,PRIMARY KEY(order_id,product_id), FOREIGN KEY(order_id) REFERENCES orders(order_id), FOREIGN KEY(product_id) REFERENCES products(product_id));
INSERT INTO customers VALUES ('C1','North','Alice@Example.Test',NULL),('C2','North','bob@example.test',5),('C3','South','cara@example.test',NULL),('C4','South','dee@example.test',2),('C5','East','eve@example.test',NULL);
INSERT INTO orders VALUES (101,'C1','S1','2026-12-01',100,'paid'),(102,'C1','S1','2026-12-02',250,'paid'),(103,'C2','S1','2026-12-02',80,'refunded'),(104,'C2','S2','2026-12-03',120,'paid'),(105,'C3','S2','2026-12-04',200,'paid'),(106,'C3','S2','2026-12-04',200,'paid'),(107,'C4','S2','2026-12-05',50,'pending');
INSERT INTO products VALUES ('A1','Tea','Drink'),('B1','Rice','Food'),('A2','Coffee','Drink'),('C1','Soap','Home');
INSERT INTO items VALUES (101,'A1',2,50),(101,'B1',1,30),(102,'A1',5,50),(103,'C1',2,40),(104,'B1',4,30),(105,'A2',2,100),(106,'A2',1,200);
