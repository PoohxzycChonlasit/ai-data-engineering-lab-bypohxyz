"""Reference Solution for L02 — เปิดดูเฉพาะหลังพยายามทำด้วยตนเองแล้วเท่านั้น"""
from common import sql_db


def customer_summary(min_total=0):
    """คำอธิบาย:
    - LEFT JOIN รักษาลูกค้าที่ยังไม่เคยซื้อ (D) ไว้
    - COALESCE แปลง NULL เป็น 0 เพื่อให้การเปรียบเทียบใน HAVING ทำงานถูกต้อง
    - COUNT(DISTINCT s.invoice) นับจำนวนบิลจริง ไม่นับซ้ำตามจำนวนแถวสินค้า
    """
    sql = """
        SELECT
            c.customer,
            COALESCE(SUM(s.quantity * s.price), 0) AS total_amount,
            COUNT(DISTINCT s.invoice) AS distinct_invoices
        FROM customers c
        LEFT JOIN sales s ON c.customer = s.customer
        GROUP BY c.customer
        HAVING COALESCE(SUM(s.quantity * s.price), 0) >= ?
        ORDER BY c.customer
    """
    with sql_db() as db:
        return db.execute(sql, (min_total,)).fetchall()


def latest_sale_per_customer():
    """คำอธิบาย:
    - CTE แยกขั้นการจัดอันดับออกจากการกรอง rn = 1 (เพราะ SQL ไม่อนุญาตให้กรอง Window function ใน WHERE โดยตรง)
    - ใส่ line_id DESC เป็น tie-breaker เมื่อวันเดียวกันมีหลายรายการ
    """
    sql = """
        WITH ranked AS (
            SELECT
                customer,
                line_id,
                day,
                ROW_NUMBER() OVER (PARTITION BY customer ORDER BY day DESC, line_id DESC) AS rn
            FROM sales
        )
        SELECT customer, line_id, day
        FROM ranked
        WHERE rn = 1
        ORDER BY customer
    """
    with sql_db() as db:
        return db.execute(sql).fetchall()
