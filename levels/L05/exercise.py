def build_daily_summary(rows):
    """Guided + Independent TODO:
    1. Deduplicate rows ตาม line_id (เก็บแถวแรก) เพื่อให้ pipeline เป็น idempotent
    2. สรุปรายวันเป็น [(day, distinct_invoices, total_revenue), ...] เรียงตาม day ASC
    """
    # TODO(student): deduplicate ด้วย line_id แล้วรวมยอดและนับ distinct invoice ตาม day
    raise NotImplementedError
