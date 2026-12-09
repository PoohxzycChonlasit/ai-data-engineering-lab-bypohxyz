import sqlite3


def verify(m):
    # Section 1
    db = sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE pos_tx(tx_id INT, store TEXT, day TEXT, amount INT);
        INSERT INTO pos_tx VALUES (1,'S1','2026-12-01',100),(2,'S1','2026-12-02',50),(3,'S2','2026-12-01',80);
    """)
    assert m.sec1_running_total(db) == [("S1", 1, 100), ("S1", 2, 150), ("S2", 3, 80)]

    # Section 2
    rows = [
        {"store": "S1", "amount": "100"},
        {"store": "S1", "amount": "-30"},
        {"store": "", "amount": "50"},
        {"store": "S2", "amount": "bad"},
    ]
    assert m.sec2_net_and_quarantine(rows) == ({"S1": 70}, 2)

    # Section 3
    assert m.sec3_assign_clusters([[0.0, 0.0], [9.0, 9.0], [5.0, 5.0]], [[0.0, 0.0], [10.0, 10.0]]) == [0, 1, 0]
