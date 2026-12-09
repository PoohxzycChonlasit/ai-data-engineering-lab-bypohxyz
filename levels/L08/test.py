def verify(m):
    from common import spark_session,spark_sales
    s=spark_session()
    try:
        df=spark_sales(s)
        assert [tuple(r) for r in m.rfm(df,'2026-12-06').collect()]==[('A',2,2,180),('B',1,2,135),('C',2,1,200)]
        assert [tuple(r) for r in m.rfm(df,'2026-12-02').collect()]==[('A',1,1,130),('B',0,1,75)]
    finally:s.stop()
