"""L01 Type-Along Example: SQL SELECT, WHERE, Expression, ORDER BY (SQLite bridge)."""
from pathlib import Path
import sys

# เพิ่มโฟลเดอร์รากของโปรเจกต์เข้า sys.path เพื่อให้ import common ได้เมื่อรันจาก root
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from common import sql_db

# เปิดฐานข้อมูล SQLite ในหน่วยความจำที่โหลด data/sales.csv และ data/customers.csv ไว้แล้ว
with sql_db() as db:
    sql = """
        SELECT line_id, quantity * price AS amount
        FROM sales
        WHERE quantity >= 3
        ORDER BY line_id
    """
    rows = db.execute(sql).fetchall()
    print(rows)
