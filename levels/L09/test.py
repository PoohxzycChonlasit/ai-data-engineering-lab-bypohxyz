def verify(m):
    from common import spark_session
    s = spark_session()
    try:
        df = s.sql(
            "SELECT 1 AS recency, 1 AS frequency, 10.0 AS monetary UNION ALL "
            "SELECT 2, 1, 12.0 UNION ALL "
            "SELECT 8, 5, 90.0 UNION ALL "
            "SELECT 9, 6, 110.0"
        )
        out = m.cluster(df, 2)
        assert out.count() == 4 and "scaled" in out.columns
        labels = [r.prediction for r in out.select("prediction").distinct().collect()]
        assert set(labels) == {0, 1}
    finally:
        s.stop()
