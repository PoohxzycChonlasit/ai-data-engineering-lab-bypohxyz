"""Reference Solution for L01 — เปิดดูเฉพาะหลังพยายามทำด้วยตนเองแล้วเท่านั้น"""
from common import sql_db


def query(min_qty):
    """คำอธิบาย:
    - ใช้ parameter binding (?) แทน f-string เพื่อป้องกัน SQL Injection และให้ driver จัดการชนิดข้อมูล
    - ORDER BY line_id ทำให้ผลลัพธ์ deterministic ตรวจสอบซ้ำได้ทุกครั้ง
    """
    sql = """
        SELECT line_id, quantity * price AS amount
        FROM sales
        WHERE quantity >= ?
        ORDER BY line_id
    """
    with sql_db() as db:
        return db.execute(sql, (min_qty,)).fetchall()


def query_customer_sales(customer, min_amount):
    """คำอธิบาย:
    - ใช้ quantity * price >= ? ใน WHERE แทน alias amount เพื่อให้สอดคล้องกับ Standard SQL และ MySQL
    - ใช้ ORDER BY amount DESC, line_id ASC เพื่อกำหนด tie-breaker ที่ชัดเจนเมื่อยอดเงินเท่ากัน
    """
    sql = """
        SELECT line_id, invoice, quantity * price AS amount
        FROM sales
        WHERE customer = ? AND quantity * price >= ?
        ORDER BY amount DESC, line_id ASC
    """
    with sql_db() as db:
        return db.execute(sql, (customer, min_amount)).fetchall()
