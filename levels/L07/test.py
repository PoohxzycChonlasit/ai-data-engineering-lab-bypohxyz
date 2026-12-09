def verify(m):
    from common import spark_session,spark_sales
    s=spark_session()
    try:
        df=spark_sales(s)
        assert [tuple(r) for r in m.latest(df).collect()]==[('A',4),('B',6),('C',5)]
        assert m.latest(df.limit(0)).count()==0
        tie=df.filter('line_id IN (1,2)')
        assert [tuple(r) for r in m.latest(tie).collect()]==[('A',2)]
    finally:s.stop()
