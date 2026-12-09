def sec1_region_revenue(db):
    """Section 1 (30 pts): คืน [(region, total_revenue), ...] จาก regions LEFT JOIN orders
    ใช้ COALESCE(SUM(qty * price), 0) เรียงตาม region ASC
    """
    raise NotImplementedError


def sec2_clean_dedup_revenue(rows):
    """Section 2 (35 pts): Deduplicate ตาม order_id (เก็บแถวแรกที่ valid), ตัด qty <= 0 หรือ price < 0 หรือ type ผิด
    คืน dict {customer: total_revenue}
    """
    raise NotImplementedError


def sec3_rfm_scaled(rows, as_of_day):
    """Section 3 (35 pts): คำนวณ Full-History RFM ต่อลูกค้า เรียงตาม customer ASC
    คืน list[dict] ที่มีคีย์: customer, recency, frequency, monetary, z_monetary (population z-score)
    """
    raise NotImplementedError
