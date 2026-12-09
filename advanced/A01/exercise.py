def safe_customer_revenue(db):
    """TODO: ป้องกัน Join Fanout ระหว่าง sales กับ promos โดย pre-aggregate แยกใน CTE ก่อน LEFT JOIN
    คืน [(customer, total_sales, promo_count), ...] เรียงตาม customer ASC
    """
    raise NotImplementedError
