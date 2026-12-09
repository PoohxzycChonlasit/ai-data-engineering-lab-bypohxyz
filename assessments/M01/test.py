import sqlite3


def verify(m):
    # Section 1
    db = sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE regions(region TEXT PRIMARY KEY);
        CREATE TABLE orders(id INT, region TEXT, qty INT, price INT);
        INSERT INTO regions VALUES ('Central'),('North'),('South');
        INSERT INTO orders VALUES (1,'Central',2,100),(2,'North',1,50),(3,'Central',1,50);
    """)
    assert m.sec1_region_revenue(db) == [("Central", 250), ("North", 50), ("South", 0)]

    # Section 2
    raw = [
        {"order_id": "10", "customer": "U1", "qty": "2", "price": "40"},
        {"order_id": "10", "customer": "U1", "qty": "2", "price": "40"},
        {"order_id": "11", "customer": "U2", "qty": "-1", "price": "50"},
        {"order_id": "12", "customer": "U2", "qty": "3", "price": "20"},
    ]
    assert m.sec2_clean_dedup_revenue(raw) == {"U1": 80, "U2": 60}

    # Section 3
    rfm_rows = [
        {"customer": "U1", "invoice": "V1", "day": "2026-12-01", "qty": 2, "price": 50},
        {"customer": "U1", "invoice": "V1", "day": "2026-12-01", "qty": 1, "price": 50},
        {"customer": "U2", "invoice": "V2", "day": "2026-12-05", "qty": 1, "price": 50},
    ]
    out = m.sec3_rfm_scaled(rfm_rows, "2026-12-06")
    assert len(out) == 2
    assert out[0]["customer"] == "U1" and out[0]["recency"] == 5 and out[0]["frequency"] == 1 and out[0]["monetary"] == 150
    assert out[1]["customer"] == "U2" and out[1]["recency"] == 1 and out[1]["frequency"] == 1 and out[1]["monetary"] == 50
    assert abs(out[0]["z_monetary"] - 1.0) < 1e-9 and abs(out[1]["z_monetary"] - (-1.0)) < 1e-9
