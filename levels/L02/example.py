"""L02 Type-Along Example: LEFT JOIN, GROUP BY, COALESCE (SQLite bridge)."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from common import sql_db

with sql_db() as db:
    sql = """
        SELECT c.customer, COALESCE(SUM(s.quantity * s.price), 0) AS total
        FROM customers c
        LEFT JOIN sales s ON c.customer = s.customer
        GROUP BY c.customer
        ORDER BY c.customer
    """
    print(db.execute(sql).fetchall())
