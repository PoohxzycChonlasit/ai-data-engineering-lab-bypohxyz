from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from common import spark_session, spark_sales
from pyspark.sql import functions as F
spark=spark_session()
try:
    df=spark_sales(spark)
    df.printSchema()
    df.filter(F.col('quantity')>=3).select('line_id',(F.col('quantity')*F.col('price')).alias('amount')).orderBy('line_id').show()
finally:
    spark.stop()
