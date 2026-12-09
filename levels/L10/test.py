from common import read_rows


def verify(m):
    rows = read_rows()
    mart = m.build_rfm_mart(rows, "2026-12-06")
    assert mart == [
        {"customer": "A", "recency": 2, "frequency": 2, "monetary": 180},
        {"customer": "B", "recency": 1, "frequency": 2, "monetary": 135},
        {"customer": "C", "recency": 2, "frequency": 1, "monetary": 200},
    ]
    # Reconciliation invariant
    assert sum(x["monetary"] for x in mart) == 515
    assert m.build_rfm_mart([], "2026-12-06") == []

    # Standardization check (including constant column edge case)
    z = m.standardize_matrix([[10.0, 5.0], [20.0, 5.0]])
    assert abs(z[0][0] - (-1.0)) < 1e-9 and abs(z[1][0] - 1.0) < 1e-9
    assert z[0][1] == 0.0 and z[1][1] == 0.0
    assert m.standardize_matrix([]) == []
