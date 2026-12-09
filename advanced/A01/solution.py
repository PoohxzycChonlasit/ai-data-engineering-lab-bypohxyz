"""Reference Solution for A01"""


def safe_customer_revenue(db):
    sql = """
        WITH s_agg AS (
            SELECT customer, SUM(amount) AS total_sales FROM sales GROUP BY customer
        ),
        p_agg AS (
            SELECT customer, COUNT(*) AS promo_count FROM promos GROUP BY customer
        )
        SELECT c.customer, COALESCE(s.total_sales, 0), COALESCE(p.promo_count, 0)
        FROM customers c
        LEFT JOIN s_agg s ON c.customer = s.customer
        LEFT JOIN p_agg p ON c.customer = p.customer
        ORDER BY c.customer
    """
    return db.execute(sql).fetchall()
