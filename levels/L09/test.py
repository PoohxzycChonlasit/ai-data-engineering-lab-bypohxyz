def verify(m):
    from common import spark_session
    s=spark_session()
    try:
        df=s.createDataFrame([(1,1,10.0),(2,1,12.0),(8,5,90.0),(9,6,110.0)],['recency','frequency','monetary'])
        out=m.cluster(df,2)
        assert out.count()==4 and 'scaled' in out.columns
        labels=[r.prediction for r in out.select('prediction').distinct().collect()]
        assert set(labels)=={0,1}
    finally:s.stop()
