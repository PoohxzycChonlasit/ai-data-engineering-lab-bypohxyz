def sql_top_customers(db, min_total):
    """TODO (40 pts): คืน [(customer, total), ...] จาก sales ที่ SUM(quantity*price) >= min_total เรียงตาม customer ASC"""
    raise NotImplementedError


def clean_and_sum(rows):
    """TODO (30 pts): ข้ามแถวที่ quantity หรือ price แปลงเป็น int ไม่ได้หรือ <= 0 แล้วคืนผลรวม quantity*price"""
    raise NotImplementedError


def distinct_days_per_customer(rows):
    """TODO (30 pts): คืน dict {customer: count_of_distinct_days}"""
    raise NotImplementedError
