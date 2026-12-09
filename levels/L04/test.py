def verify(m):
    sample = [
        {"line_id": "1", "invoice": "I1", "customer": "A", "day": "2026-12-01", "quantity": "2", "price": "50"},
        {"line_id": "1", "invoice": "I1", "customer": "A", "day": "2026-12-01", "quantity": "2", "price": "50"},
        {"line_id": "2", "invoice": "I2", "customer": "B", "day": "2026-12-02", "quantity": "0", "price": "50"},
        {"line_id": "3", "invoice": "I3", "customer": "", "day": "2026-12-02", "quantity": "1", "price": "50"},
        {"line_id": "bad", "invoice": "I4", "customer": "C", "day": "2026-12-02", "quantity": "1", "price": "50"},
        {"line_id": "5", "invoice": "I5", "customer": "C", "day": "2026-12-03", "quantity": "3", "price": "0"},
    ]
    clean, rejects = m.clean_sales(sample)
    assert len(clean) == 2
    assert [r["line_id"] for r in clean] == [1, 5]
    assert clean[0]["quantity"] == 2 and clean[1]["price"] == 0
    assert len(rejects) == 4
    assert m.clean_sales([]) == ([], [])
