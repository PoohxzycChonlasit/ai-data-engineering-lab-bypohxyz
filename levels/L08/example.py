from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from common import spark_session,spark_sales
from pyspark.sql import functions as F
s=spark_session()
try:
    df=spark_sales(s)
    df.groupBy('customer').agg(F.countDistinct('invoice').alias('frequency'),F.sum(F.col('quantity')*F.col('price')).alias('monetary')).orderBy('customer').show()
finally:s.stop()
