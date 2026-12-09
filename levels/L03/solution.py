"""Reference Solution for L03"""


def revenue_by_customer(rows):
    """ใช้ dict.get(c, 0) เพื่อสะสมยอดขายแบบ O(1) และแปลง str->int อย่างปลอดภัย"""
    totals = {}
    for r in rows:
        c = r["customer"]
        totals[c] = totals.get(c, 0) + int(r["quantity"]) * int(r["price"])
    return totals


def distinct_invoice_count(rows):
    """ใช้ set ต่อลูกค้าเพื่อป้องกันการนับซ้ำเมื่อ 1 invoice มีหลายรายการสินค้า"""
    seen = {}
    for r in rows:
        seen.setdefault(r["customer"], set()).add(r["invoice"])
    return {c: len(invs) for c, invs in seen.items()}
