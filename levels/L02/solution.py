from common import sql_db
def totals():
    with sql_db() as db:
        return db.execute("SELECT c.customer, COALESCE(SUM(s.quantity*s.price),0) FROM customers c LEFT JOIN sales s ON c.customer=s.customer GROUP BY c.customer ORDER BY c.customer").fetchall()
