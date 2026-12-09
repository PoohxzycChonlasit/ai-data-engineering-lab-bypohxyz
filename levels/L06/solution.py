from pyspark.sql import functions as F
def filter_sales(df,min_qty):
    return df.filter(F.col('quantity')>=min_qty).select('line_id',(F.col('quantity')*F.col('price')).alias('amount')).orderBy('line_id')
