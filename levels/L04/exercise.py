def clean_sales(rows):
    """Guided + Independent TODO:
    รับ list[dict] คืน (clean, rejects)
    - clean: list[dict] ที่ผ่านเกณฑ์ (line_id, quantity, price เป็น int; customer/invoice ไม่ว่าง; quantity > 0; price >= 0; line_id ไม่ซ้ำ)
    - rejects: list[tuple[dict, str]] เก็บ (row, reason) สำหรับแถวที่ไม่ผ่าน
    """
    # TODO(student): ตรวจ schema/types, range, missing string และ duplicate line_id
    raise NotImplementedError
