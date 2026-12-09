def verify(m):
    # 1. Guided exercise: query(min_qty)
    assert m.query(2) == [(1, 100), (3, 75), (5, 200), (6, 60)]
    assert m.query(4) == [(5, 200)]
    assert m.query(5) == []
    # Edge case: threshold <= 0 returns all 6 rows ordered by line_id
    assert m.query(0) == [(1, 100), (2, 30), (3, 75), (4, 50), (5, 200), (6, 60)]

    # 2. Independent exercise: query_customer_sales(customer, min_amount)
    assert m.query_customer_sales("A", 50) == [(1, "I1", 100), (4, "I3", 50)]
    assert m.query_customer_sales("A", 0) == [(1, "I1", 100), (4, "I3", 50), (2, "I1", 30)]
    assert m.query_customer_sales("B", 60) == [(3, "I2", 75), (6, "I5", 60)]
    # Edge cases: threshold too high and unknown customer (e.g., customer D with no sales)
    assert m.query_customer_sales("C", 201) == []
    assert m.query_customer_sales("D", 0) == []
