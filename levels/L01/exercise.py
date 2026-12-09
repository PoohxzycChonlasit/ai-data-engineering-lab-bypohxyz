from common import sql_db


def query(min_qty):
    """Guided TODO: คืน [(line_id, amount), ...] ที่ quantity >= min_qty เรียงตาม line_id ASC"""
    # TODO(student): เขียน parameterized SELECT โดยใช้ ? และส่ง (min_qty,)
    raise NotImplementedError


def query_customer_sales(customer, min_amount):
    """Independent TODO: คืน [(line_id, invoice, amount), ...] ของ customer ที่ quantity*price >= min_amount
    เรียงตาม amount DESC, line_id ASC
    """
    # TODO(student): เขียน parameterized SELECT โดยใช้ WHERE customer = ? AND quantity * price >= ?
    raise NotImplementedError
