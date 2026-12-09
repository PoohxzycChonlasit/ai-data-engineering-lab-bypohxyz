"""Reference Solution for L04"""


def clean_sales(rows):
    """แยกข้อมูลดีและข้อมูลเสียแบบ Quarantine Pattern พร้อมเหตุผลชัดเจน"""
    clean = []
    rejects = []
    seen_ids = set()
    for r in rows:
        try:
            line_id = int(r["line_id"])
            qty = int(r["quantity"])
            price = int(r["price"])
            customer = str(r["customer"]).strip()
            invoice = str(r["invoice"]).strip()
        except (ValueError, TypeError, KeyError):
            rejects.append((r, "invalid_type"))
            continue
        if not customer or not invoice:
            rejects.append((r, "missing_key"))
            continue
        if qty <= 0 or price < 0:
            rejects.append((r, "invalid_range"))
            continue
        if line_id in seen_ids:
            rejects.append((r, "duplicate_line_id"))
            continue
        seen_ids.add(line_id)
        clean.append({
            **r,
            "line_id": line_id,
            "customer": customer,
            "invoice": invoice,
            "quantity": qty,
            "price": price,
        })
    return clean, rejects
