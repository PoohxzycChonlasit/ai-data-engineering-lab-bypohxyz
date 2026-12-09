from pyspark.sql import functions as F, Window
def latest(df):
    w=Window.partitionBy('customer').orderBy(F.col('day').desc(),F.col('line_id').desc())
    return df.withColumn('rn',F.row_number().over(w)).filter(F.col('rn')==1).select('customer','line_id').orderBy('customer')
