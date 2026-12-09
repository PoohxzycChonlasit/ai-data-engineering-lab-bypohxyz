from common import sql_db, read_rows


def verify(m):
    with sql_db() as db:
        assert m.sql_top_customers(db, 150) == [("A", 180), ("C", 200)]
    assert m.clean_and_sum([
        {"quantity": "2", "price": "50"},
        {"quantity": "-1", "price": "50"},
        {"quantity": "bad", "price": "10"},
    ]) == 100
    assert m.distinct_days_per_customer(read_rows()) == {"A": 2, "B": 2, "C": 1}
