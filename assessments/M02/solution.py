"""Answer Key for M02 — Mock Exam Variant B"""


def sec1_running_total(db):
    sql = """
        SELECT
            store,
            tx_id,
            SUM(amount) OVER (PARTITION BY store ORDER BY day, tx_id) AS running_total
        FROM pos_tx
        ORDER BY store, day, tx_id
    """
    return db.execute(sql).fetchall()


def sec2_net_and_quarantine(rows):
    net = {}
    rejects = 0
    for r in rows:
        try:
            store = str(r["store"]).strip()
            amt = int(r["amount"])
        except (ValueError, TypeError, KeyError):
            rejects += 1
            continue
        if not store:
            rejects += 1
            continue
        net[store] = net.get(store, 0) + amt
    return net, rejects


def sec3_assign_clusters(points, centroids):
    labels = []
    for p in points:
        best_i = 0
        best_d = None
        for i, c in enumerate(centroids):
            d = sum((a - b) ** 2 for a, b in zip(p, c))
            if best_d is None or d < best_d:
                best_d = d
                best_i = i
        labels.append(best_i)
    return labels
