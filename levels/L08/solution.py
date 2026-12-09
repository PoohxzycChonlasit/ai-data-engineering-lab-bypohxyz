from pyspark.sql import functions as F
def rfm(df,as_of):
    cutoff=F.to_date(F.lit(as_of))
    return (df.filter(F.col('day')<=cutoff).groupBy('customer').agg(F.max('day').alias('last'),F.countDistinct('invoice').alias('frequency'),F.sum(F.col('quantity')*F.col('price')).alias('monetary')).select('customer',F.datediff(cutoff,F.col('last')).alias('recency_days'),'frequency','monetary').orderBy('customer'))
