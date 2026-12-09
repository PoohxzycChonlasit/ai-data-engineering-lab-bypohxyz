def verify(m):
    # 1. Guided: customer_summary
    assert m.customer_summary(0) == [("A", 180, 2), ("B", 135, 2), ("C", 200, 1), ("D", 0, 0)]
    assert m.customer_summary(150) == [("A", 180, 2), ("C", 200, 1)]
    assert m.customer_summary(201) == []

    # 2. Independent: latest_sale_per_customer
    assert m.latest_sale_per_customer() == [
        ("A", 4, "2026-12-04"),
        ("B", 6, "2026-12-05"),
        ("C", 5, "2026-12-04"),
    ]
