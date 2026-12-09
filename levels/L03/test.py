from common import read_rows


def verify(m):
    rows = read_rows()
    assert m.revenue_by_customer(rows) == {"A": 180, "B": 135, "C": 200}
    assert m.revenue_by_customer([]) == {}
    assert m.revenue_by_customer([{"customer": "Z", "quantity": 0, "price": 99}]) == {"Z": 0}

    assert m.distinct_invoice_count(rows) == {"A": 2, "B": 2, "C": 1}
    assert m.distinct_invoice_count([]) == {}
    assert m.distinct_invoice_count([
        {"customer": "K", "invoice": "I9"},
        {"customer": "K", "invoice": "I9"},
        {"customer": "K", "invoice": "I10"},
    ]) == {"K": 2}
