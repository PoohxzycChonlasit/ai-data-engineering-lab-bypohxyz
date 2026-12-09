from common import sql_db


def customer_summary(min_total=0):
    """Guided TODO: คืน [(customer, total_amount, distinct_invoices), ...]
    จาก customers LEFT JOIN sales กรองกลุ่มที่ total_amount >= min_total เรียงตาม customer ASC
    """
    # TODO(student): ใช้ LEFT JOIN, COALESCE(SUM(...), 0), COUNT(DISTINCT s.invoice), GROUP BY, HAVING
    raise NotImplementedError


def latest_sale_per_customer():
    """Independent TODO: ใช้ CTE + ROW_NUMBER() OVER (PARTITION BY customer ORDER BY day DESC, line_id DESC)
    คืน [(customer, line_id, day), ...] เฉพาะแถวล่าสุด (rn = 1) เรียงตาม customer ASC
    """
    # TODO(student): เขียน CTE ranked และเลือก rn = 1
    raise NotImplementedError
