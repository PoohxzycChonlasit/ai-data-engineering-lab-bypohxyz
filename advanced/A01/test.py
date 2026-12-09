import sqlite3


def verify(m):
    db = sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE customers(customer TEXT PRIMARY KEY);
        CREATE TABLE sales(id INT, customer TEXT, amount INT);
        CREATE TABLE promos(id INT, customer TEXT, code TEXT);
        INSERT INTO customers VALUES ('A'),('B'),('C');
        INSERT INTO sales VALUES (1,'A',100),(2,'A',50),(3,'B',200);
        INSERT INTO promos VALUES (1,'A','P1'),(2,'A','P2'),(3,'A','P3');
    """)
    assert m.safe_customer_revenue(db) == [("A", 150, 3), ("B", 200, 0), ("C", 0, 0)]
