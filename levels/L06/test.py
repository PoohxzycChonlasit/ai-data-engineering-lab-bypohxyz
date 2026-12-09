def verify(m):
    from common import spark_session,spark_sales
    s=spark_session()
    try:
        df=spark_sales(s)
        assert [tuple(r) for r in m.filter_sales(df,2).collect()]==[(1,100),(3,75),(5,200),(6,60)]
        assert m.filter_sales(df,5).count()==0
    finally:s.stop()
