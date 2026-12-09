from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from common import sql_db
with sql_db() as db:
    print(db.execute("SELECT customer, SUM(quantity*price) AS total FROM sales GROUP BY customer ORDER BY customer").fetchall())
