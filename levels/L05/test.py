from common import read_rows


def verify(m):
    rows = read_rows()
    expected = [
        ("2026-12-01", 1, 130),
        ("2026-12-02", 1, 75),
        ("2026-12-04", 2, 250),
        ("2026-12-05", 1, 60),
    ]
    assert m.build_daily_summary(rows) == expected
    # Idempotency check: duplicated input batch must produce identical output
    assert m.build_daily_summary(rows + rows) == expected
    assert m.build_daily_summary([]) == []
