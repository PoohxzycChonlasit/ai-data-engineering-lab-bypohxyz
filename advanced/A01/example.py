"""A01 Example: Inspecting EXPLAIN QUERY PLAN before and after creating an index."""
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE orders(id INTEGER PRIMARY KEY, customer TEXT, amount INT)")
db.executemany("INSERT INTO orders VALUES (?,?,?)", [(i, f"C{i%5}", i * 10) for i in range(1, 51)])
print("Before index:", db.execute("EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer='C1'").fetchall())
db.execute("CREATE INDEX idx_orders_customer ON orders(customer)")
print("After index:", db.execute("EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer='C1'").fetchall())
